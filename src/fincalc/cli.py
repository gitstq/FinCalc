"""
FinCalc CLI - Main entry point.
Lightweight Financial Calculator Toolbox.
"""

import argparse
import sys

from . import __version__
from .utils.display import print_banner, print_header, print_kv, success, error, warning, info, green, bold


def create_parser():
    """Create the argument parser."""
    parser = argparse.ArgumentParser(
        prog="fincalc",
        description="💰 FinCalc - Lightweight Financial Calculator Toolbox CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  fincalc dcf --cash-flows 100,120,140,160,180 --discount-rate 10
  fincalc compound --principal 10000 --rate 8 --years 10
  fincalc compound --regular --monthly 500 --rate 8 --years 20
  fincalc loan --principal 500000 --rate 4.9 --years 30
  fincalc portfolio --returns 0.05,-0.02,0.03,0.08,-0.01,0.04
  fincalc tax --purchase 10000 --sale 15000 --months 24
  fincalc dcf --wacc --equity 1000 --debt 500 --cost-equity 12 --cost-debt 6
        """,
    )

    parser.add_argument(
        "-v", "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # DCF command
    dcf_parser = subparsers.add_parser(
        "dcf", help="DCF valuation & WACC calculator",
        description="Discounted Cash Flow valuation and WACC calculation."
    )
    dcf_parser.add_argument("--cash-flows", type=str, help="Comma-separated FCFs (e.g., 100,120,140)")
    dcf_parser.add_argument("--discount-rate", type=float, help="Discount rate / WACC (%%)")
    dcf_parser.add_argument("--terminal-growth", type=float, help="Terminal growth rate (%%)")
    dcf_parser.add_argument("--tv-multiple", type=float, help="Terminal value multiple")
    dcf_parser.add_argument("--sensitivity", action="store_true", help="Show sensitivity analysis")
    dcf_parser.add_argument("--wacc", action="store_true", help="WACC calculator mode")
    dcf_parser.add_argument("--equity", type=float, help="Market value of equity (WACC mode)")
    dcf_parser.add_argument("--debt", type=float, help="Market value of debt (WACC mode)")
    dcf_parser.add_argument("--cost-equity", type=float, help="Cost of equity %% (WACC mode)")
    dcf_parser.add_argument("--cost-debt", type=float, help="Cost of debt %% (WACC mode)")
    dcf_parser.add_argument("--tax-rate", type=float, help="Corporate tax rate %% (WACC mode)")

    # Compound command
    compound_parser = subparsers.add_parser(
        "compound", help="Compound interest & investment calculator",
        description="Calculate compound interest and regular investment returns."
    )
    compound_parser.add_argument("--principal", type=float, help="Initial investment amount")
    compound_parser.add_argument("--rate", type=float, help="Annual interest rate (%%)")
    compound_parser.add_argument("--years", type=int, help="Investment period in years")
    compound_parser.add_argument(
        "--frequency", type=str, default="annually",
        choices=["annually", "quarterly", "monthly", "daily"],
        help="Compounding frequency (default: annually)"
    )
    compound_parser.add_argument("--regular", action="store_true", help="Regular investment mode")
    compound_parser.add_argument("--monthly", type=float, help="Monthly contribution (regular mode)")

    # Portfolio command
    portfolio_parser = subparsers.add_parser(
        "portfolio", help="Portfolio performance analysis",
        description="Analyze portfolio returns, VaR, and correlation."
    )
    portfolio_parser.add_argument("--returns", type=str, help="Comma-separated returns (e.g., 0.05,-0.02)")
    portfolio_parser.add_argument("--file", type=str, help="CSV file with returns data")
    portfolio_parser.add_argument("--risk-free", type=float, help="Risk-free rate %% (default: 3%%)")
    portfolio_parser.add_argument("--var", action="store_true", help="Value at Risk mode")
    portfolio_parser.add_argument("--confidence", type=float, help="VaR confidence level %% (default: 95%%)")
    portfolio_parser.add_argument("--investment", type=float, help="Investment value for VaR (default: 10000)")
    portfolio_parser.add_argument("--correlation", action="store_true", help="Correlation matrix mode")
    portfolio_parser.add_argument("--names", type=str, help="Comma-separated asset names (correlation mode)")

    # Loan command
    loan_parser = subparsers.add_parser(
        "loan", help="Loan payment calculator",
        description="Calculate loan payments and amortization schedule."
    )
    loan_parser.add_argument("--principal", type=float, help="Loan amount")
    loan_parser.add_argument("--rate", type=float, help="Annual interest rate (%%)")
    loan_parser.add_argument("--years", type=int, help="Loan term in years")
    loan_parser.add_argument("--equal-principal", action="store_true", help="Equal principal repayment")

    # Tax command
    tax_parser = subparsers.add_parser(
        "tax", help="Capital gains tax calculator",
        description="Calculate capital gains tax with holding period optimization."
    )
    tax_parser.add_argument("--purchase", type=float, help="Purchase price")
    tax_parser.add_argument("--sale", type=float, help="Sale price")
    tax_parser.add_argument("--months", type=int, help="Holding period in months")
    tax_parser.add_argument("--tax-short", type=float, help="Short-term tax rate %% (default: 20%%)")
    tax_parser.add_argument("--tax-long", type=float, help="Long-term tax rate %% (default: 10%%)")
    tax_parser.add_argument("--tax-super", type=float, help="Super long-term tax rate %% (default: 0%%)")

    return parser


def main():
    """Main entry point."""
    parser = create_parser()
    args = parser.parse_args()

    if not args.command:
        print_banner()
        parser.print_help()
        print()
        print(info("Run 'fincalc <command> --help' for detailed usage of each command."))
        return

    # Import commands lazily
    from .commands import dcf, compound, portfolio, loan, tax

    command_map = {
        "dcf": dcf,
        "compound": compound,
        "portfolio": portfolio,
        "loan": loan,
        "tax": tax,
    }

    if args.command in command_map:
        try:
            command_map[args.command].run(args)
        except KeyboardInterrupt:
            print()
            print(warning("Operation cancelled by user."))
            sys.exit(1)
        except Exception as e:
            print()
            print(error(f"Unexpected error: {e}"))
            sys.exit(1)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
