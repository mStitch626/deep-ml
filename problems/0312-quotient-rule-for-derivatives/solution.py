import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    def d_xn(n, x, coeff):
        if n == 0:
            return 0
        return coeff * n * x**(n-1)
    
    n_g, n_h = len(g_coeffs) - 1, len(h_coeffs) - 1
    g = sum([coeff*x**i for i,coeff in zip(range(n_g, - 1, -1), g_coeffs)])
    g_prime = sum([d_xn(i, x, coeff) for i,coeff in zip(range(n_g, - 1, -1), g_coeffs)])
    h = sum([coeff*x**i for i,coeff in zip(range(n_h, - 1, -1), h_coeffs)])

    h_prime = sum([d_xn(i, x, coeff) for i,coeff in zip(range(n_h, - 1, -1), h_coeffs)])
    
    df_dx = (g_prime * h -  g * h_prime) / h**2
    
    return df_dx
    