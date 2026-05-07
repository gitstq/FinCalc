"""Loan Calculator command - Loan payment analysis."""

from ..core.calculator import loan_payment
from ..utils.display import (
    print_header, print_table, print_kv, success, info, warning
)


def run(args):
    """Execute loan calculation."""
    print_header("🏦 Loan Payment Calculator")

    principal = args.principal or _prompt_float("Loan Amount: ")
    annual_rate = (args.rate or _prompt_float("Annual Interest Rate (%): ")) / 100
    years = int(args.years or _prompt_float("Loan Term (years): "))
    payment_type = "equal_principal" if args.equal_principal else "equal_payment"

    result = loan_payment(principal, annual_rate, years, payment_type)

    if "error" in result:
        print(warning(result["error"]))
        return

    if payment_type == "equal_payment":
        _display_equal_payment(result, principal, annual_rate, years)
    else:
        _display_equal_principal(result, principal, annual_rate, years)


def _display_equal_payment(result, principal, annual_rate, years):
    """Display equal installment loan results."""
    print(success("Equal Installment (Annuity) Results"))
    print()
    print_kv("Loan Amount", f"${principal:>12,.2f}")
    print_kv("Annual Interest Rate", f"{annual_rate * 100:.2f}%")
    print_kv("Loan Term", f"{years} years ({result['total_months']} months)")
    print_kv("Total Payment", f"${result['total_payment']:>12,.2f}")
    print_kv("Total Interest", f"${result['total_interest']:>12,.2f}")
    print()
    print(f"  {'═' * 50}")
    print_kv("Monthly Payment", f"${result['monthly_payment']:>12,.2f}", value_color="\033[92m")
    print(f"  {'═' * 50}")

    # Yearly breakdown
    print()
    print(info("Yearly Payment Breakdown"))
    print()

    monthly_rate = annual_rate / 12
    remaining = principal
    headers = ["Year", "Payment", "Principal", "Interest", "Remaining"]
    rows = []

    for year in range(1, years + 1):
        year_principal = 0
        year_interest = 0
        year_payment = 0

        for _ in range(12):
            interest = remaining * monthly_rate
            princ = result["monthly_payment"] - interest
            remaining -= princ
            year_principal += princ
            year_interest += interest
            year_payment += result["monthly_payment"]

        rows.append([
            f"  {year}",
            f"  ${year_payment:>10,.0f}",
            f"  ${year_principal:>10,.0f}",
            f"  ${year_interest:>10,.0f}",
            f"  ${max(remaining, 0):>10,.0f}",
        ])

    print_table(headers, rows, [8, 14, 14, 14, 14])


def _display_equal_principal(result, principal, annual_rate, years):
    """Display equal principal loan results."""
    print(success("Equal Principal Repayment Results"))
    print()
    print_kv("Loan Amount", f"${principal:>12,.2f}")
    print_kv("Annual Interest Rate", f"{annual_rate * 100:.2f}%")
    print_kv("Loan Term", f"{years} years ({result['total_months']} months)")
    print_kv("Monthly Principal", f"${result['monthly_principal']:>12,.2f}")
    print_kv("Total Payment", f"${result['total_payment']:>12,.2f}")
    print_kv("Total Interest", f"${result['total_interest']:>12,.2f}")
    print()
    print(f"  {'═' * 50}")
    print_kv("First Month Payment", f"${result['first_monthly_payment']:>12,.2f}")
    print_kv("Last Month Payment", f"${result['last_monthly_payment']:>12,.2f}")
    print(f"  {'═' * 50}")


def _prompt_float(prompt):
    """Prompt user for a float value."""
    try:
        return float(input(f"    {prompt}").strip())
    except (ValueError, EOFError):
        return 0.0
