"""
Core financial calculation engine.
All financial formulas implemented with pure Python math.
"""

import math
from typing import List, Tuple, Optional


def present_value(future_value: float, rate: float, periods: int) -> float:
    """Calculate present value.

    PV = FV / (1 + r)^n

    Args:
        future_value: Future value amount.
        rate: Discount rate per period (as decimal, e.g. 0.05 for 5%).
        periods: Number of periods.

    Returns:
        Present value.
    """
    return future_value / ((1 + rate) ** periods)


def future_value(present_value: float, rate: float, periods: int) -> float:
    """Calculate future value with compound interest.

    FV = PV * (1 + r)^n

    Args:
        present_value: Current value / principal.
        rate: Interest rate per period (as decimal).
        periods: Number of periods.

    Returns:
        Future value.
    """
    return present_value * ((1 + rate) ** periods)


def compound_interest(
    principal: float,
    rate: float,
    periods: int,
    compounding_freq: int = 1
) -> Tuple[float, float, List[Tuple[int, float]]]:
    """Calculate compound interest with detailed period breakdown.

    Args:
        principal: Initial investment amount.
        rate: Annual interest rate (as decimal).
        periods: Number of years.
        compounding_freq: Compounding frequency per year (1=annual, 4=quarterly, 12=monthly, 365=daily).

    Returns:
        Tuple of (final_amount, total_interest, period_breakdown).
    """
    effective_rate = rate / compounding_freq
    total_periods = periods * compounding_freq
    breakdown = []
    current = principal

    for i in range(1, total_periods + 1):
        interest = current * effective_rate
        current += interest
        if i % compounding_freq == 0:
            year = i // compounding_freq
            breakdown.append((year, round(current, 2)))

    total_interest = current - principal
    return round(current, 2), round(total_interest, 2), breakdown


def regular_investment_return(
    monthly_contribution: float,
    annual_return: float,
    years: int
) -> Tuple[float, float, float]:
    """Calculate future value of regular (monthly) investments.

    FV = PMT * [((1 + r)^n - 1) / r]

    Args:
        monthly_contribution: Monthly investment amount.
        annual_return: Expected annual return rate (as decimal).
        years: Investment horizon in years.

    Returns:
        Tuple of (total_value, total_contributed, total_earnings).
    """
    monthly_rate = annual_return / 12
    total_months = years * 12

    if monthly_rate == 0:
        total_value = monthly_contribution * total_months
    else:
        total_value = monthly_contribution * (
            ((1 + monthly_rate) ** total_months - 1) / monthly_rate
        )

    total_contributed = monthly_contribution * total_months
    total_earnings = total_value - total_contributed

    return round(total_value, 2), round(total_contributed, 2), round(total_earnings, 2)


def dcf_valuation(
    free_cash_flows: List[float],
    discount_rate: float,
    terminal_growth_rate: float = 0.02,
    terminal_value_multiple: Optional[float] = None
) -> dict:
    """Perform Discounted Cash Flow (DCF) valuation.

    Args:
        free_cash_flows: List of projected free cash flows for each year.
        discount_rate: WACC / discount rate (as decimal).
        terminal_growth_rate: Perpetual growth rate for terminal value (as decimal).
        terminal_value_multiple: Optional explicit terminal value multiple.

    Returns:
        Dictionary with DCF analysis results.
    """
    pv_fcfs = []
    total_pv_fcfs = 0.0

    for i, fcf in enumerate(free_cash_flows, 1):
        pv = present_value(fcf, discount_rate, i)
        pv_fcfs.append(round(pv, 2))
        total_pv_fcfs += pv

    # Terminal value calculation
    last_fcf = free_cash_flows[-1] if free_cash_flows else 0
    if terminal_value_multiple is not None:
        terminal_value = last_fcf * terminal_value_multiple
    else:
        if discount_rate > terminal_growth_rate:
            terminal_value = last_fcf * (1 + terminal_growth_rate) / (discount_rate - terminal_growth_rate)
        else:
            terminal_value = 0.0

    pv_terminal = present_value(terminal_value, discount_rate, len(free_cash_flows))
    enterprise_value = total_pv_fcfs + pv_terminal

    return {
        "pv_fcfs": pv_fcfs,
        "total_pv_fcfs": round(total_pv_fcfs, 2),
        "terminal_value": round(terminal_value, 2),
        "pv_terminal_value": round(pv_terminal, 2),
        "enterprise_value": round(enterprise_value, 2),
        "discount_rate": discount_rate,
        "terminal_growth_rate": terminal_growth_rate,
    }


def wacc(
    equity_value: float,
    debt_value: float,
    cost_of_equity: float,
    cost_of_debt: float,
    tax_rate: float = 0.25
) -> dict:
    """Calculate Weighted Average Cost of Capital (WACC).

    WACC = E/V * Re + D/V * Rd * (1 - Tc)

    Args:
        equity_value: Market value of equity.
        debt_value: Market value of debt.
        cost_of_equity: Cost of equity (as decimal).
        cost_of_debt: Cost of debt (as decimal).
        tax_rate: Corporate tax rate (as decimal).

    Returns:
        Dictionary with WACC breakdown.
    """
    total_value = equity_value + debt_value
    if total_value == 0:
        return {"wacc": 0.0, "error": "Total value cannot be zero"}

    equity_weight = equity_value / total_value
    debt_weight = debt_value / total_value
    wacc_value = equity_weight * cost_of_equity + debt_weight * cost_of_debt * (1 - tax_rate)

    return {
        "wacc": round(wacc_value, 6),
        "equity_weight": round(equity_weight, 4),
        "debt_weight": round(debt_weight, 4),
        "after_tax_cost_of_debt": round(cost_of_debt * (1 - tax_rate), 6),
    }


def loan_payment(
    principal: float,
    annual_rate: float,
    years: int,
    payment_type: str = "equal_payment"
) -> dict:
    """Calculate loan payment details.

    Args:
        principal: Loan amount.
        annual_rate: Annual interest rate (as decimal).
        years: Loan term in years.
        payment_type: "equal_payment" (equal installment) or "equal_principal" (equal principal).

    Returns:
        Dictionary with loan analysis results.
    """
    monthly_rate = annual_rate / 12
    total_months = years * 12

    if payment_type == "equal_payment":
        # Equal installment (annuity)
        if monthly_rate == 0:
            monthly_payment = principal / total_months
        else:
            monthly_payment = principal * (
                monthly_rate * (1 + monthly_rate) ** total_months
            ) / ((1 + monthly_rate) ** total_months - 1)

        total_payment = monthly_payment * total_months
        total_interest = total_payment - principal

        return {
            "type": "equal_payment",
            "monthly_payment": round(monthly_payment, 2),
            "total_payment": round(total_payment, 2),
            "total_interest": round(total_interest, 2),
            "principal": principal,
            "total_months": total_months,
        }

    elif payment_type == "equal_principal":
        # Equal principal repayment
        monthly_principal = principal / total_months
        total_interest = 0.0
        first_payment = 0.0
        last_payment = 0.0

        for month in range(1, total_months + 1):
            interest = (principal - monthly_principal * (month - 1)) * monthly_rate
            total_interest += interest
            payment = monthly_principal + interest
            if month == 1:
                first_payment = payment
            if month == total_months:
                last_payment = payment

        total_payment = principal + total_interest

        return {
            "type": "equal_principal",
            "first_monthly_payment": round(first_payment, 2),
            "last_monthly_payment": round(last_payment, 2),
            "monthly_principal": round(monthly_principal, 2),
            "total_payment": round(total_payment, 2),
            "total_interest": round(total_interest, 2),
            "principal": principal,
            "total_months": total_months,
        }

    else:
        return {"error": f"Unknown payment type: {payment_type}"}


def portfolio_stats(returns: List[float], risk_free_rate: float = 0.03) -> dict:
    """Calculate portfolio performance statistics.

    Args:
        returns: List of periodic returns (as decimals, e.g. 0.05 for 5%).
        risk_free_rate: Risk-free rate for Sharpe ratio (as decimal, annualized).

    Returns:
        Dictionary with portfolio statistics.
    """
    if not returns:
        return {"error": "No returns data provided"}

    n = len(returns)

    # Mean return
    mean_return = sum(returns) / n

    # Standard deviation (population)
    variance = sum((r - mean_return) ** 2 for r in returns) / n
    std_dev = math.sqrt(variance)

    # Annualized metrics (assuming monthly returns)
    annualized_return = (1 + mean_return) ** 12 - 1
    annualized_volatility = std_dev * math.sqrt(12)

    # Sharpe ratio
    if annualized_volatility > 0:
        sharpe_ratio = (annualized_return - risk_free_rate) / annualized_volatility
    else:
        sharpe_ratio = 0.0

    # Maximum drawdown
    cumulative = 1.0
    peak = 1.0
    max_drawdown = 0.0

    for r in returns:
        cumulative *= (1 + r)
        if cumulative > peak:
            peak = cumulative
        drawdown = (peak - cumulative) / peak
        if drawdown > max_drawdown:
            max_drawdown = drawdown

    # Best and worst periods
    best_return = max(returns)
    worst_return = min(returns)

    # Positive/Negative periods
    positive_periods = sum(1 for r in returns if r > 0)
    negative_periods = sum(1 for r in returns if r < 0)
    win_rate = positive_periods / n if n > 0 else 0

    return {
        "total_periods": n,
        "mean_return": round(mean_return, 6),
        "std_deviation": round(std_dev, 6),
        "annualized_return": round(annualized_return, 6),
        "annualized_volatility": round(annualized_volatility, 6),
        "sharpe_ratio": round(sharpe_ratio, 4),
        "max_drawdown": round(max_drawdown, 6),
        "best_return": round(best_return, 6),
        "worst_return": round(worst_return, 6),
        "positive_periods": positive_periods,
        "negative_periods": negative_periods,
        "win_rate": round(win_rate, 4),
    }


def value_at_risk(
    returns: List[float],
    confidence_level: float = 0.95,
    investment_value: float = 10000.0
) -> dict:
    """Calculate Value at Risk (VaR) using historical simulation.

    Args:
        returns: List of historical returns (as decimals).
        confidence_level: Confidence level (e.g. 0.95 for 95%).
        investment_value: Current portfolio/investment value.

    Returns:
        Dictionary with VaR analysis.
    """
    if not returns:
        return {"error": "No returns data provided"}

    sorted_returns = sorted(returns)
    n = len(sorted_returns)
    index = int((1 - confidence_level) * n)

    var_return = sorted_returns[index] if index < n else sorted_returns[-1]
    var_amount = investment_value * abs(var_return)

    # Conditional VaR (Expected Shortfall)
    tail_returns = sorted_returns[:index + 1]
    cvar_return = sum(tail_returns) / len(tail_returns) if tail_returns else var_return
    cvar_amount = investment_value * abs(cvar_return)

    return {
        "confidence_level": confidence_level,
        "var_return": round(var_return, 6),
        "var_amount": round(var_amount, 2),
        "cvar_return": round(cvar_return, 6),
        "cvar_amount": round(cvar_amount, 2),
        "investment_value": investment_value,
        "data_points": n,
    }


def capital_gains_tax(
    purchase_price: float,
    sale_price: float,
    holding_period_months: int,
    tax_rate_short: float = 0.20,
    tax_rate_long: float = 0.10,
    tax_rate_super: float = 0.00
) -> dict:
    """Calculate capital gains tax.

    Args:
        purchase_price: Original purchase price.
        sale_price: Sale price.
        holding_period_months: Holding period in months.
        tax_rate_short: Short-term capital gains tax rate.
        tax_rate_long: Long-term capital gains tax rate.
        tax_rate_super: Super long-term (e.g. >5 years) tax rate.

    Returns:
        Dictionary with tax analysis.
    """
    gain = sale_price - purchase_price
    gain_pct = (gain / purchase_price) * 100 if purchase_price > 0 else 0

    if holding_period_months >= 60 and tax_rate_super < tax_rate_long:
        rate = tax_rate_super
        category = "super_long_term"
    elif holding_period_months >= 12:
        rate = tax_rate_long
        category = "long_term"
    else:
        rate = tax_rate_short
        category = "short_term"

    tax_amount = max(0, gain * rate)
    net_profit = gain - tax_amount

    return {
        "purchase_price": purchase_price,
        "sale_price": sale_price,
        "gain": round(gain, 2),
        "gain_pct": round(gain_pct, 2),
        "holding_period_months": holding_period_months,
        "category": category,
        "tax_rate": rate,
        "tax_amount": round(tax_amount, 2),
        "net_profit": round(net_profit, 2),
        "effective_tax_rate": round((tax_amount / gain) * 100, 2) if gain > 0 else 0,
    }


def correlation_matrix(data: List[List[float]]) -> List[List[float]]:
    """Calculate correlation matrix for multiple return series.

    Args:
        data: List of return series (each series is a list of floats).

    Returns:
        Correlation matrix as 2D list.
    """
    n_series = len(data)
    n_points = len(data[0]) if data else 0

    if n_points == 0:
        return [[0.0] * n_series for _ in range(n_series)]

    # Calculate means
    means = [sum(series) / n_points for series in data]

    # Calculate standard deviations
    stds = []
    for i, series in enumerate(data):
        variance = sum((x - means[i]) ** 2 for x in series) / n_points
        stds.append(math.sqrt(variance) if variance > 0 else 0)

    # Calculate correlation matrix
    matrix = []
    for i in range(n_series):
        row = []
        for j in range(n_series):
            if stds[i] == 0 or stds[j] == 0:
                row.append(0.0)
                continue

            covariance = sum(
                (data[i][k] - means[i]) * (data[j][k] - means[j])
                for k in range(n_points)
            ) / n_points

            correlation = covariance / (stds[i] * stds[j])
            row.append(round(min(max(correlation, -1.0), 1.0), 4))
        matrix.append(row)

    return matrix
