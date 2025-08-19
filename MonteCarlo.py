# ---------------------------
# IMPORT LIBRARIES
# ---------------------------
import numpy as np 
import matplotlib.pyplot as plt 
import scipy.stats as stats 
from IPython.display import display   # for rendering interactive widgets in Jupyter

# ---------------------------
# BLACK-SCHOLES ANALYTICAL FORMULA
# ---------------------------
def black_scholes_call(S0, K, T, r, sigma): 
    """
    Compute the analytical Black-Scholes price of a European call option.

    Parameters:
    - S0: current stock price
    - K: strike price
    - T: time to maturity (in years)
    - r: risk-free interest rate
    - sigma: volatility of the underlying asset

    Returns:
    - Call option price under Black-Scholes model
    """
    # Compute d1 and d2 (standard terms in the BS formula)
    d1 = (np.log(S0/K) + (r + sigma**2/2)*T) / (sigma*np.sqrt(T))
    d2 = d1 - sigma*np.sqrt(T)
    
    # Apply the Black-Scholes formula
    return S0*stats.norm.cdf(d1) - K*np.exp(-r*T)*stats.norm.cdf(d2)


# ---------------------------
# INTERACTIVE PLOTS (with ipywidgets)
# ---------------------------
from ipywidgets import interactive 
import ipywidgets as widgets 

def plot_bs_price(S0, K, T, r, sigma): 
    """
    Plot the Black-Scholes call option price and terminal stock price distribution.
    """
    # Calculate the option price for the current parameters
    price = black_scholes_call(S0, K, T, r, sigma)

    # Create a figure with 2 subplots
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10, 6), facecolor='white')
    plt.style.use('default')
    
    # ---------------------------
    # Subplot 1: Option price curve
    # ---------------------------
    # Generate a range of stock prices around current S0
    S_range = np.linspace(max(0, S0-50), S0+50, 200)
    # Compute the corresponding option prices
    prices = [black_scholes_call(s, K, T, r, sigma) for s in S_range]

    # Plot the theoretical price curve
    ax1.plot(S_range, prices, color='red', linewidth=2, label='Option Price Curve')
    # Highlight the current stock price and its option price
    ax1.scatter(S0, price, color='blue', s=100, zorder=5, label='Current Price')

    # Add axis labels, title, legend, and grid
    ax1.set_xlabel('Underlying Price ($)', fontsize=12)
    ax1.set_ylabel('Option Price ($)', fontsize=12)
    ax1.set_title('Black-Scholes Call Option Price', fontsize=14, pad=15)
    ax1.grid(True, alpha=0.3)
    ax1.legend(fontsize=10)

    # Display current parameters in a text box
    param_text = (
        f'Parameters:\n'
        f'Strike (K): ${K:.2f}\n'
        f'Maturity (T): {T:.1f}y\n'
        f'Rate (r): {r:.1%}\n'
        f'Vol (σ): {sigma:.1%}'
    )
    ax1.text(0.02, 0.98, param_text, transform=ax1.transAxes, 
             verticalalignment='top', bbox=dict(boxstyle='round', facecolor='white', alpha=0.8))

    # ---------------------------
    # Subplot 2: Terminal stock price distribution
    # ---------------------------
    # Simulate terminal stock prices under geometric Brownian motion
    n_samples = 10000
    Z = np.random.standard_normal(n_samples)
    ST = S0 * np.exp((r - 0.5*sigma**2)*T + sigma*np.sqrt(T)*Z)

    # Plot histogram of simulated terminal prices
    ax2.hist(ST, bins=50, density=True, alpha=0.7, color='#2E86C1')
    # Add vertical lines for S0 and strike price
    ax2.axvline(x=S0, color='#E74C3C', linestyle='--', label='Current Price')
    ax2.axvline(x=K, color='green', linestyle='--', label='Strike Price')
    
    # Labels and title
    ax2.set_xlabel('Terminal Stock Price ($)', fontsize=12)
    ax2.set_ylabel('Density', fontsize=12)
    ax2.set_title('Terminal Price Distribution', fontsize=14, pad=15)
    ax2.grid(True, alpha=0.3)
    ax2.legend(fontsize=10)
    
    plt.tight_layout()
    plt.show()
    
    # Print the current option price in the console
    print(f"Option price for S0=${S0:.2f}: ${price:.4f}")


# ---------------------------
# CREATE INTERACTIVE SLIDERS
# ---------------------------
interactive_plot = interactive(
    plot_bs_price,
    S0=widgets.FloatSlider(value=100, min=50, max=150, step=1,
                           description='Stock Price ($):',
                           continuous_update=False,
                           style={'description_width': 'initial'}),
    K=widgets.FloatSlider(value=100, min=50, max=150, step=1,
                          description='Strike Price ($):',
                          continuous_update=False,
                          style={'description_width': 'initial'}),
    T=widgets.FloatSlider(value=1, min=0.1, max=3, step=0.1,
                          description='Time to Maturity (years):',
                          continuous_update=False,
                          style={'description_width': 'initial'}),
    r=widgets.FloatSlider(value=0.05, min=0, max=0.2, step=0.01,
                          description='Risk-free Rate:',
                          continuous_update=False,
                          style={'description_width': 'initial'}),
    sigma=widgets.FloatSlider(value=0.2, min=0.05, max=0.5, step=0.05,
                              description='Volatility:',
                              continuous_update=False,
                              style={'description_width': 'initial'})
)

# Display interactive plot in Jupyter
display(interactive_plot)


# ---------------------------
# MONTE CARLO SIMULATION VS ANALYTICAL PRICE
# ---------------------------

# Parameters (could also be set via widgets)
n_simulations = 100000
S0, K, T, r, sigma = 100, 100, 1, 0.05, 0.2 

# Simulate terminal stock prices using Monte Carlo
Z = np.random.standard_normal(n_simulations)
ST = S0 * np.exp((r - 0.5*sigma**2)*T + sigma * np.sqrt(T)*Z)

# Compute payoffs (call option payoff = max(ST - K, 0))
payoffs = np.maximum(ST - K, 0)

# Discount expected payoff to get Monte Carlo price
mc_price = np.exp(-r * T) * np.mean(payoffs)

# Compute Black-Scholes analytical price for comparison
bs_price = black_scholes_call(S0, K, T, r, sigma)


# ---------------------------
# PLOTS FOR MONTE CARLO ANALYSIS
# ---------------------------
fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(15, 5))

# Plot 1: Distribution of simulated terminal stock prices
ax1.hist(ST, bins=50, density=True, alpha=0.7)
ax1.set_title('Terminal Stock Price Distribution')
ax1.set_xlabel('Stock Price')
ax1.set_ylabel('Density')

# Plot 2: Distribution of option payoffs
ax2.hist(payoffs, bins=50, density=True, alpha=0.7)
ax2.set_title('Option Payoff Distribution')
ax2.set_xlabel('Payoff')
ax2.set_ylabel('Density')

# Plot 3: Convergence of Monte Carlo estimate
n_steps = 10000          # number of different simulation sizes to test
step_size = 100          # increase in number of simulations per step
n_simulations_list = np.arange(100, 100000, step_size)
mc_prices = []

# Re-run Monte Carlo with increasing number of simulations
for n in n_simulations_list: 
    Z = np.random.standard_normal(n)
    ST = S0 * np.exp((r - 0.5 * sigma**2)*T + sigma*np.sqrt(T)*Z)
    payoffs = np.maximum(ST - K, 0)
    mc_prices.append(np.exp(-r * T) * np.mean(payoffs))

# Plot convergence curve (Monte Carlo vs Analytical)
ax3.semilogx(n_simulations_list, mc_prices, 'b-', alpha=0.7, label='Monte Carlo')
ax3.axhline(y=bs_price, color='r', linestyle='--', label='Black-Scholes')
ax3.set_xlabel('Number of simulations')
ax3.set_ylabel('Option price')
ax3.set_title('Price Convergence')
ax3.legend()
ax3.grid(True)

plt.tight_layout()
plt.show()

# ---------------------------
# FINAL OUTPUT: Compare MC vs Analytical price
# ---------------------------
print(f"Monte Carlo Price: {mc_price:.4f}")
print(f"Black-Scholes Price: {bs_price:.4f}")
