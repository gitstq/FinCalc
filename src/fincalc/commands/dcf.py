"""DCF Valuation command - Discounted Cash Flow analysis."""

from ..core.calculator import dcf_valuation, wacc
from ..utils.display import (
    print_header, print_table, print_kv, success, info, warning
)


def run(args):
    """Execute DCF valuation analysis."""
    if args.wacc:
        _wacc_mode(args)
    else:
        _dcf_mode(args)


def _dcf_mode(args):
    """Run DCF valuation."""
    print_header("📊 DCF Valuation - Discounted Cash Flow Analysis")

    # Parse cash flows
    if args.cash_flows:
        try:
            fcfs = [float(x.strip()) for x in args.cash_flows.split(",")]
        except ValueError:
            print("  ✗ Invalid cash flow format. Use comma-separated values, e.g.: 100,120,140,160,180")
            return
    else:
        # Interactive mode
        print(info("Enter projected free cash flows for each year (enter empty to finish):"))
        fcfs = []
        year = 1
        while True:
            try:
                val = input(f"    Year {year} FCF: ").strip()
                if not val:
                    break
                fcfs.append(float(val))
                year += 1
            except ValueError:
                print(warning("Please enter a valid number."))
            except (EOFError, KeyboardInterrupt):
                print()
                break

    if not fcfs:
        print(warning("No cash flows provided."))
        return

    discount_rate = args.discount_rate / 100 if args.discount_rate else 0.10
    terminal_growth = args.terminal_growth / 100 if args.terminal_growth else 0.02
    tv_multiple = args.tv_multiple

    # Run DCF
    result = dcf_valuation(fcfs, discount_rate, terminal_growth, tv_multiple)

    # Display results
    print(success("DCF Valuation Results"))
    print()

    # Cash flow breakdown table
    headers = ["Year", "FCF", "PV of FCF"]
    rows = []
    for i, (fcf, pv) in enumerate(zip(fcfs, result["pv_fcfs"]), 1):
        rows.append([f"  {i}", f"  {fcf:>12,.2f}", f"  {pv:>12,.2f}"])

    print_table(headers, rows, [8, 16, 16])
    print()

    print_kv("Discount Rate (WACC)", f"{discount_rate * 100:.2f}%")
    print_kv("Terminal Growth Rate", f"{terminal_growth * 100:.2f}%")
    print_kv("Total PV of FCFs", f"{result['total_pv_fcfs']:>12,.2f}")
    print_kv("Terminal Value", f"{result['terminal_value']:>12,.2f}")
    print_kv("PV of Terminal Value", f"{result['pv_terminal_value']:>12,.2f}")
    print()

    # Enterprise value highlight
    ev = result["enterprise_value"]
    print(f"  {'═' * 50}")
    print_kv("Enterprise Value", f"{ev:>12,.2f}", value_color="\033[92m")
    print(f"  {'═' * 50}")

    # Sensitivity analysis
    if args.sensitivity:
        _sensitivity_analysis(fcfs, terminal_growth, tv_multiple)


def _sensitivity_analysis(fcfs, base_growth, tv_multiple):
    """Show sensitivity analysis table."""
    print()
    print(info("Sensitivity Analysis - Enterprise Value"))
    print()

    rates = [0.06, 0.08, 0.10, 0.12, 0.14]
    growths = [0.00, 0.01, 0.02, 0.03, 0.04]

    headers = ["Rate \\ Growth"] + [f"{g * 100:.1f}%" for g in growths]
    rows = []
    for r in rates:
        row = [f"  {r * 100:.1f}%"]
        for g in growths:
            res = dcf_valuation(fcfs, r, g, tv_multiple)
            row.append(f"  {res['enterprise_value']:>10,.0f}")
        rows.append(row)

    print_table(headers, rows, [16] + [14] * len(growths))


def _wacc_mode(args):
    """Run WACC calculation."""
    print_header("📊 WACC Calculator - Weighted Average Cost of Capital")

    equity = args.equity or _prompt_float("Market Value of Equity: ")
    debt = args.debt or _prompt_float("Market Value of Debt: ")
    cost_equity = args.cost_equity / 100 if args.cost_equity else _prompt_float("Cost of Equity (%): ") / 100
    cost_debt = args.cost_debt / 100 if args.cost_debt else _prompt_float("Cost of Debt (%): ") / 100
    tax_rate = args.tax_rate / 100 if args.tax_rate else 0.25

    result = wacc(equity, debt, cost_equity, cost_debt, tax_rate)

    if "error" in result:
        print(warning(result["error"]))
        return

    print(success("WACC Calculation Results"))
    print()
    print_kv("Equity Value", f"{equity:>12,.2f}")
    print_kv("Debt Value", f"{debt:>12,.2f}")
    print_kv("Total Capital", f"{equity + debt:>12,.2f}")
    print_kv("Equity Weight", f"{result['equity_weight'] * 100:.2f}%")
    print_kv("Debt Weight", f"{result['debt_weight'] * 100:.2f}%")
    print_kv("Cost of Equity", f"{cost_equity * 100:.2f}%")
    print_kv("Cost of Debt (Pre-tax)", f"{cost_debt * 100:.2f}%")
    print_kv("Cost of Debt (After-tax)", f"{result['after_tax_cost_of_debt'] * 100:.2f}%")
    print_kv("Tax Rate", f"{tax_rate * 100:.2f}%")
    print()
    print(f"  {'═' * 50}")
    print_kv("WACC", f"{result['wacc'] * 100:.4f}%", value_color="\033[92m")
    print(f"  {'═' * 50}")


def _prompt_float(prompt):
    """Prompt user for a float value."""
    try:
        return float(input(f"    {prompt}").strip())
    except (ValueError, EOFError):
        return 0.0
