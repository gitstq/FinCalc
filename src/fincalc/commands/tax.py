"""Tax Calculator command - Capital gains tax analysis."""

from ..core.calculator import capital_gains_tax
from ..utils.display import (
    print_header, print_kv, success, info, warning
)


def run(args):
    """Execute tax calculation."""
    print_header("🧾 Capital Gains Tax Calculator")

    purchase = args.purchase or _prompt_float("Purchase Price: ")
    sale = args.sale or _prompt_float("Sale Price: ")
    months = int(args.months or _prompt_float("Holding Period (months): "))

    tax_short = args.tax_short / 100 if args.tax_short else 0.20
    tax_long = args.tax_long / 100 if args.tax_long else 0.10
    tax_super = args.tax_super / 100 if args.tax_super else 0.00

    result = capital_gains_tax(purchase, sale, months, tax_short, tax_long, tax_super)

    print(success("Capital Gains Tax Analysis"))
    print()

    category_names = {
        "short_term": "Short-term (< 1 year)",
        "long_term": "Long-term (≥ 1 year)",
        "super_long_term": "Super long-term (≥ 5 years)",
    }

    print_kv("Purchase Price", f"${result['purchase_price']:>12,.2f}")
    print_kv("Sale Price", f"${result['sale_price']:>12,.2f}")
    print_kv("Capital Gain", f"${result['gain']:>12,.2f}", value_color="\033[92m" if result['gain'] > 0 else "\033[91m")
    print_kv("Return", f"{result['gain_pct']:>12.2f}%")
    print_kv("Holding Period", f"{result['holding_period_months']} months")
    print_kv("Tax Category", category_names.get(result['category'], result['category']))
    print_kv("Applicable Tax Rate", f"{result['tax_rate'] * 100:.1f}%")
    print_kv("Tax Amount", f"${result['tax_amount']:>12,.2f}")
    print()
    print(f"  {'═' * 50}")
    print_kv("Net Profit (After Tax)", f"${result['net_profit']:>12,.2f}", value_color="\033[92m")
    print(f"  {'═' * 50}")

    # Show comparison
    print()
    print(info("Tax Rate Comparison"))
    print()

    # Calculate for all categories
    for cat_name, cat_months, cat_rate in [
        ("Short-term", 6, tax_short),
        ("Long-term", 24, tax_long),
        ("Super long-term", 72, tax_super),
    ]:
        r = capital_gains_tax(purchase, sale, cat_months, tax_short, tax_long, tax_super)
        marker = " ◄ current" if r["category"] == result["category"] else ""
        print_kv(
            f"  {cat_name} ({cat_rate * 100:.0f}%)",
            f"Tax: ${r['tax_amount']:>10,.2f} | Net: ${r['net_profit']:>10,.2f}{marker}"
        )


def _prompt_float(prompt):
    """Prompt user for a float value."""
    try:
        return float(input(f"    {prompt}").strip())
    except (ValueError, EOFError):
        return 0.0
