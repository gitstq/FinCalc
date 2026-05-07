"""Tests for core financial calculations."""

import math
import sys
import os

# Add src to path for testing
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from fincalc.core.calculator import (
    present_value, future_value, compound_interest,
    regular_investment_return, dcf_valuation, wacc,
    loan_payment, portfolio_stats, value_at_risk,
    capital_gains_tax, correlation_matrix
)


def test_present_value():
    """Test present value calculation."""
    # PV of 1000 at 5% for 10 years
    pv = present_value(1000, 0.05, 10)
    expected = 1000 / (1.05 ** 10)
    assert abs(pv - expected) < 0.01, f"Expected {expected}, got {pv}"
    print("  ✓ present_value")


def test_future_value():
    """Test future value calculation."""
    # FV of 1000 at 5% for 10 years
    fv = future_value(1000, 0.05, 10)
    expected = 1000 * (1.05 ** 10)
    assert abs(fv - expected) < 0.01, f"Expected {expected}, got {fv}"
    print("  ✓ future_value")


def test_compound_interest():
    """Test compound interest calculation."""
    amount, interest, breakdown = compound_interest(1000, 0.05, 10, 1)
    expected = 1000 * (1.05 ** 10)
    assert abs(amount - round(expected, 2)) < 0.01, f"Expected {expected}, got {amount}"
    assert interest > 0, "Interest should be positive"
    assert len(breakdown) == 10, f"Expected 10 years, got {len(breakdown)}"
    print("  ✓ compound_interest")


def test_compound_interest_monthly():
    """Test monthly compound interest."""
    amount, interest, breakdown = compound_interest(1000, 0.12, 1, 12)
    expected = 1000 * (1.01 ** 12)
    assert abs(amount - round(expected, 2)) < 0.01, f"Expected {expected}, got {amount}"
    print("  ✓ compound_interest (monthly)")


def test_regular_investment_return():
    """Test regular investment return calculation."""
    total, contributed, earnings = regular_investment_return(100, 0.12, 10)
    assert total > contributed, "Total should exceed contributions"
    assert earnings > 0, "Earnings should be positive"
    assert abs(contributed - 12000) < 0.01, f"Expected 12000, got {contributed}"
    print("  ✓ regular_investment_return")


def test_regular_investment_zero_rate():
    """Test regular investment with zero return."""
    total, contributed, earnings = regular_investment_return(100, 0, 10)
    assert abs(total - 12000) < 0.01, f"Expected 12000, got {total}"
    assert abs(earnings) < 0.01, f"Expected 0 earnings, got {earnings}"
    print("  ✓ regular_investment_return (zero rate)")


def test_dcf_valuation():
    """Test DCF valuation."""
    fcfs = [100, 120, 140, 160, 180]
    result = dcf_valuation(fcfs, 0.10, 0.02)
    assert result["enterprise_value"] > 0, "EV should be positive"
    assert result["total_pv_fcfs"] > 0, "PV of FCFs should be positive"
    assert result["terminal_value"] > 0, "Terminal value should be positive"
    assert len(result["pv_fcfs"]) == 5, "Should have 5 PV entries"
    print("  ✓ dcf_valuation")


def test_dcf_with_tv_multiple():
    """Test DCF with explicit terminal value multiple."""
    fcfs = [100, 110, 120]
    result = dcf_valuation(fcfs, 0.10, 0.02, terminal_value_multiple=10)
    assert result["terminal_value"] == 1200, f"Expected 1200, got {result['terminal_value']}"
    print("  ✓ dcf_valuation (TV multiple)")


def test_wacc():
    """Test WACC calculation."""
    result = wacc(1000, 500, 0.12, 0.06, 0.25)
    assert result["wacc"] > 0, "WACC should be positive"
    assert abs(result["equity_weight"] - 0.6667) < 0.01, "Equity weight incorrect"
    assert abs(result["debt_weight"] - 0.3333) < 0.01, "Debt weight incorrect"
    print("  ✓ wacc")


def test_wacc_zero_total():
    """Test WACC with zero total value."""
    result = wacc(0, 0, 0.12, 0.06)
    assert "error" in result, "Should return error for zero total"
    print("  ✓ wacc (zero total)")


def test_loan_equal_payment():
    """Test equal installment loan."""
    result = loan_payment(100000, 0.06, 30, "equal_payment")
    assert result["monthly_payment"] > 0, "Monthly payment should be positive"
    assert result["total_payment"] > result["principal"], "Total should exceed principal"
    assert result["total_interest"] > 0, "Interest should be positive"
    print("  ✓ loan_payment (equal installment)")


def test_loan_equal_principal():
    """Test equal principal loan."""
    result = loan_payment(100000, 0.06, 30, "equal_principal")
    assert result["first_monthly_payment"] > result["last_monthly_payment"], \
        "First payment should be higher than last"
    assert result["total_interest"] > 0, "Interest should be positive"
    print("  ✓ loan_payment (equal principal)")


def test_loan_zero_rate():
    """Test loan with zero interest rate."""
    result = loan_payment(100000, 0, 10, "equal_payment")
    assert abs(result["monthly_payment"] - 833.33) < 0.01, "Payment should be principal/months"
    print("  ✓ loan_payment (zero rate)")


def test_portfolio_stats():
    """Test portfolio statistics."""
    returns = [0.05, -0.02, 0.03, 0.08, -0.01, 0.04, 0.06, -0.03, 0.02, 0.07, 0.01, -0.02]
    result = portfolio_stats(returns, 0.03)
    assert result["total_periods"] == 12, "Should have 12 periods"
    assert result["annualized_return"] > 0, "Annualized return should be positive"
    assert result["max_drawdown"] >= 0, "Max drawdown should be non-negative"
    assert 0 <= result["win_rate"] <= 1, "Win rate should be between 0 and 1"
    print("  ✓ portfolio_stats")


def test_portfolio_empty():
    """Test portfolio with no data."""
    result = portfolio_stats([])
    assert "error" in result, "Should return error for empty data"
    print("  ✓ portfolio_stats (empty)")


def test_value_at_risk():
    """Test VaR calculation."""
    returns = [0.05, -0.02, 0.03, 0.08, -0.01, 0.04, 0.06, -0.03, 0.02, 0.07,
               0.01, -0.02, 0.04, -0.05, 0.03, 0.02, -0.01, 0.06, -0.04, 0.05]
    result = value_at_risk(returns, 0.95, 10000)
    assert result["var_amount"] > 0, "VaR amount should be positive"
    assert result["cvar_amount"] >= result["var_amount"], "CVaR should be >= VaR"
    print("  ✓ value_at_risk")


def test_capital_gains_tax():
    """Test capital gains tax calculation."""
    result = capital_gains_tax(10000, 15000, 24, 0.20, 0.10, 0.00)
    assert result["gain"] == 5000, "Gain should be 5000"
    assert result["category"] == "long_term", "24 months should be long-term"
    assert result["tax_amount"] == 500, "Tax should be 500 (10%% of 5000)"
    assert result["net_profit"] == 4500, "Net profit should be 4500"
    print("  ✓ capital_gains_tax")


def test_capital_gains_tax_short():
    """Test short-term capital gains tax."""
    result = capital_gains_tax(10000, 15000, 6, 0.20, 0.10, 0.00)
    assert result["category"] == "short_term", "6 months should be short-term"
    assert result["tax_amount"] == 1000, "Tax should be 1000 (20%% of 5000)"
    print("  ✓ capital_gains_tax (short-term)")


def test_capital_gains_tax_loss():
    """Test capital gains with a loss."""
    result = capital_gains_tax(10000, 8000, 12, 0.20, 0.10)
    assert result["gain"] == -2000, "Gain should be -2000"
    assert result["tax_amount"] == 0, "No tax on loss"
    print("  ✓ capital_gains_tax (loss)")


def test_correlation_matrix():
    """Test correlation matrix calculation."""
    data = [
        [0.05, -0.02, 0.03, 0.08],
        [0.03, -0.01, 0.02, 0.06],
    ]
    matrix = correlation_matrix(data)
    assert len(matrix) == 2, "Matrix should be 2x2"
    assert abs(matrix[0][0] - 1.0) < 0.01, "Self-correlation should be ~1.0"
    assert abs(matrix[1][1] - 1.0) < 0.01, "Self-correlation should be ~1.0"
    assert matrix[0][1] > 0.9, "Correlated series should have high correlation"
    print("  ✓ correlation_matrix")


def test_correlation_empty():
    """Test correlation with empty data."""
    matrix = correlation_matrix([])
    assert matrix == [], "Empty data should return empty matrix"
    print("  ✓ correlation_matrix (empty)")


def run_all_tests():
    """Run all tests."""
    print("\n🧪 Running FinCalc Test Suite\n")

    tests = [
        test_present_value,
        test_future_value,
        test_compound_interest,
        test_compound_interest_monthly,
        test_regular_investment_return,
        test_regular_investment_zero_rate,
        test_dcf_valuation,
        test_dcf_with_tv_multiple,
        test_wacc,
        test_wacc_zero_total,
        test_loan_equal_payment,
        test_loan_equal_principal,
        test_loan_zero_rate,
        test_portfolio_stats,
        test_portfolio_empty,
        test_value_at_risk,
        test_capital_gains_tax,
        test_capital_gains_tax_short,
        test_capital_gains_tax_loss,
        test_correlation_matrix,
        test_correlation_empty,
    ]

    passed = 0
    failed = 0

    for test in tests:
        try:
            test()
            passed += 1
        except AssertionError as e:
            print(f"  ✗ {test.__name__}: {e}")
            failed += 1
        except Exception as e:
            print(f"  ✗ {test.__name__}: Unexpected error: {e}")
            failed += 1

    print(f"\n{'═' * 50}")
    print(f"  Results: {passed} passed, {failed} failed, {passed + failed} total")
    print(f"{'═' * 50}\n")

    return failed == 0


if __name__ == "__main__":
    success = run_all_tests()
    sys.exit(0 if success else 1)
