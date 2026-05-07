"""Compound Interest command - Interest and investment return calculations."""

from ..core.calculator import compound_interest, regular_investment_return
from ..utils.display import (
    print_header, print_table, print_kv, success, info, warning
)


def run(args):
    """Execute compound interest calculation."""
    if args.regular:
        _regular_mode(args)
    else:
        _compound_mode(args)


def _compound_mode(args):
    """Run compound interest calculation."""
    print_header("📈 Compound Interest Calculator")

    principal = args.principal or _prompt_float("Initial Investment: ")
    rate = (args.rate or _prompt_float("Annual Interest Rate (%): ")) / 100
    years = int(args.years or _prompt_float("Investment Period (years): "))
    freq = _parse_frequency(args.frequency or "annually")

    result_amount, total_interest, breakdown = compound_interest(
        principal, rate, years, freq
    )

    freq_names = {1: "Annually", 4: "Quarterly", 12: "Monthly", 365: "Daily"}
    freq_name = freq_names.get(freq, f"{freq}x/year")

    print(success("Compound Interest Results"))
    print()
    print_kv("Initial Investment", f"${principal:>12,.2f}")
    print_kv("Annual Interest Rate", f"{rate * 100:.2f}%")
    print_kv("Compounding Frequency", freq_name)
    print_kv("Investment Period", f"{years} years")
    print_kv("Total Interest Earned", f"${total_interest:>12,.2f}")
    print()
    print(f"  {'═' * 50}")
    print_kv("Final Amount", f"${result_amount:>12,.2f}", value_color="\033[92m")
    print(f"  {'═' * 50}")

    # Show yearly breakdown
    if len(breakdown) <= 30:
        print()
        print(info("Year-by-Year Breakdown"))
        print()
        headers = ["Year", "Balance"]
        rows = [[f"  {y}", f"  ${bal:>12,.2f}"] for y, bal in breakdown]
        print_table(headers, rows, [10, 18])


def _regular_mode(args):
    """Run regular investment return calculation."""
    print_header("📈 Regular Investment Return Calculator")

    monthly = args.monthly or _prompt_float("Monthly Contribution: ")
    annual_return = (args.rate or _prompt_float("Expected Annual Return (%): ")) / 100
    years = int(args.years or _prompt_float("Investment Period (years): "))

    total_value, total_contributed, total_earnings = regular_investment_return(
        monthly, annual_return, years
    )

    print(success("Regular Investment Results"))
    print()
    print_kv("Monthly Contribution", f"${monthly:>12,.2f}")
    print_kv("Expected Annual Return", f"{annual_return * 100:.2f}%")
    print_kv("Investment Period", f"{years} years")
    print_kv("Total Contributions", f"${total_contributed:>12,.2f}")
    print_kv("Total Earnings", f"${total_earnings:>12,.2f}")
    print()
    print(f"  {'═' * 50}")
    print_kv("Total Value", f"${total_value:>12,.2f}", value_color="\033[92m")
    print(f"  {'═' * 50}")

    # Show milestone years
    print()
    print(info("Milestone Projections"))
    print()
    headers = ["Year", "Contributed", "Total Value", "Earnings"]
    rows = []
    for y in range(1, years + 1):
        if y % max(1, years // 6) == 0 or y == 1 or y == years:
            tv, tc, te = regular_investment_return(monthly, annual_return, y)
            rows.append([
                f"  {y}",
                f"  ${tc:>10,.0f}",
                f"  ${tv:>12,.0f}",
                f"  ${te:>10,.0f}",
            ])
    print_table(headers, rows, [8, 14, 16, 14])


def _parse_frequency(freq_str: str) -> int:
    """Parse compounding frequency string."""
    freq_map = {
        "annually": 1, "yearly": 1, "annual": 1, "1": 1,
        "quarterly": 4, "quarter": 4, "4": 4,
        "monthly": 12, "month": 12, "12": 12,
        "daily": 365, "day": 365, "365": 365,
    }
    return freq_map.get(freq_str.lower(), 12)


def _prompt_float(prompt):
    """Prompt user for a float value."""
    try:
        return float(input(f"    {prompt}").strip())
    except (ValueError, EOFError):
        return 0.0
