"""Portfolio Analysis command - Portfolio performance statistics."""

import csv
import math
from ..core.calculator import portfolio_stats, value_at_risk, correlation_matrix
from ..utils.display import (
    print_header, print_table, print_kv, success, info, warning, error
)


def run(args):
    """Execute portfolio analysis."""
    if args.var:
        _var_mode(args)
    elif args.correlation:
        _correlation_mode(args)
    else:
        _portfolio_mode(args)


def _portfolio_mode(args):
    """Run portfolio statistics analysis."""
    print_header("📋 Portfolio Performance Analysis")

    returns = _get_returns(args)

    if not returns:
        print(warning("No returns data provided."))
        return

    risk_free = args.risk_free / 100 if args.risk_free else 0.03
    result = portfolio_stats(returns, risk_free)

    if "error" in result:
        print(error(result["error"]))
        return

    print(success("Portfolio Statistics"))
    print()
    print_kv("Total Periods", result["total_periods"])
    print_kv("Mean Return (per period)", f"{result['mean_return'] * 100:.4f}%")
    print_kv("Standard Deviation", f"{result['std_deviation'] * 100:.4f}%")
    print_kv("Annualized Return", f"{result['annualized_return'] * 100:.2f}%")
    print_kv("Annualized Volatility", f"{result['annualized_volatility'] * 100:.2f}%")
    print()
    print(f"  {'═' * 50}")
    print_kv("Sharpe Ratio", f"{result['sharpe_ratio']:.4f}", value_color="\033[92m")
    print_kv("Max Drawdown", f"{result['max_drawdown'] * 100:.2f}%")
    print(f"  {'═' * 50}")
    print()
    print_kv("Best Period Return", f"{result['best_return'] * 100:.4f}%")
    print_kv("Worst Period Return", f"{result['worst_return'] * 100:.4f}%")
    print_kv("Positive Periods", f"{result['positive_periods']} ({result['win_rate'] * 100:.1f}%)")
    print_kv("Negative Periods", result["negative_periods"])


def _var_mode(args):
    """Run Value at Risk analysis."""
    print_header("⚠️  Value at Risk (VaR) Analysis")

    returns = _get_returns(args)

    if not returns:
        print(warning("No returns data provided."))
        return

    confidence = args.confidence / 100 if args.confidence else 0.95
    investment = args.investment or 10000.0

    result = value_at_risk(returns, confidence, investment)

    if "error" in result:
        print(error(result["error"]))
        return

    print(success("VaR Analysis Results"))
    print()
    print_kv("Confidence Level", f"{result['confidence_level'] * 100:.1f}%")
    print_kv("Investment Value", f"${result['investment_value']:>12,.2f}")
    print_kv("Data Points", result["data_points"])
    print()
    print(f"  {'═' * 50}")
    print_kv("VaR (Return)", f"{result['var_return'] * 100:.4f}%")
    print_kv("VaR (Amount)", f"${result['var_amount']:>12,.2f}", value_color="\033[91m")
    print_kv("CVaR / Expected Shortfall", f"${result['cvar_amount']:>12,.2f}", value_color="\033[91m")
    print(f"  {'═' * 50}")
    print()
    print(info(f"With {confidence * 100:.0f}% confidence, the maximum expected loss"))
    print(info(f"in a single period is ${result['var_amount']:,.2f} ({result['var_return'] * 100:.2f}%)."))


def _correlation_mode(args):
    """Run correlation matrix analysis."""
    print_header("🔗 Correlation Matrix Analysis")

    data = _get_multi_returns(args)

    if not data or len(data) < 2:
        print(warning("Need at least 2 return series."))
        return

    names = args.names.split(",") if args.names else [f"Asset {i+1}" for i in range(len(data))]
    matrix = correlation_matrix(data)

    print(success("Correlation Matrix"))
    print()

    headers = [""] + [f"  {n[:10]}" for n in names]
    rows = []
    for i, name in enumerate(names):
        row = [f"  {name[:10]}"]
        for j, corr in enumerate(matrix[i]):
            color = "\033[92m" if corr > 0.5 else "\033[91m" if corr < -0.5 else "\033[97m"
            row.append(f"  {corr:>8.4f}")
        rows.append(row)

    widths = [14] + [12] * len(names)
    print_table(headers, rows, widths)


def _get_returns(args):
    """Get returns data from args or interactive input."""
    if args.returns:
        try:
            return [float(x.strip()) for x in args.returns.split(",")]
        except ValueError:
            print(error("Invalid returns format. Use comma-separated decimals, e.g.: 0.05,-0.02,0.03"))
            return []

    if args.file:
        try:
            returns = []
            with open(args.file, "r") as f:
                reader = csv.reader(f)
                for row in reader:
                    for val in row:
                        val = val.strip()
                        if val:
                            try:
                                returns.append(float(val))
                            except ValueError:
                                continue
            return returns
        except FileNotFoundError:
            print(error(f"File not found: {args.file}"))
            return []

    # Interactive mode
    print(info("Enter periodic returns (as decimals, e.g. 0.05 for 5%). Enter empty to finish:"))
    returns = []
    period = 1
    while True:
        try:
            val = input(f"    Period {period}: ").strip()
            if not val:
                break
            returns.append(float(val))
            period += 1
        except ValueError:
            print(warning("Please enter a valid decimal number."))
        except (EOFError, KeyboardInterrupt):
            print()
            break
    return returns


def _get_multi_returns(args):
    """Get multiple return series from file."""
    if not args.file:
        print(warning("Please provide a CSV file with --file for correlation analysis."))
        return []

    try:
        data = []
        with open(args.file, "r") as f:
            reader = csv.reader(f)
            for row in reader:
                series = []
                for val in row:
                    val = val.strip()
                    if val:
                        try:
                            series.append(float(val))
                        except ValueError:
                            continue
                if series:
                    data.append(series)
        return data
    except FileNotFoundError:
        print(error(f"File not found: {args.file}"))
        return []
