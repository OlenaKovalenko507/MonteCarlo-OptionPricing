## Interactive Black–Scholes vs Monte Carlo Option Pricing
This project provides code that combines theoretical and numerical methods to price European call options. 
-Features: 
- Analytical Black-Scholes pricing
- Monte Carlo simulation of terminal stock prices and option payoffs
- Interactive sliders to adjust model parameters and dynamically visualize results
- A convergence analysis to show how Monte Carlo estimates approximate the analytical price

## Motivation
Based on the educational walkthrough from the video “Monte Carlo Simulation and Black–Scholes for Pricing Options”,
this code aims to deepen understanding by enabling users to explore the sensitivity of option prices to key inputs such as volatility, time to maturity, and stock price.

## Features
| Feature                       | Description                                                                                                    |
| ----------------------------- | -------------------------------------------------------------------------------------------------------------- |
| **Analytical Pricing**        | Computes European call option prices using the Black–Scholes formula                                           |
| **Monte Carlo Simulation**    | Simulates a large number of terminal stock prices to estimate option price by averaging discounted payoffs     |
| **Interactive Visualization** | Sliders for `S0`, `K`, `T`, `r`, and `σ` that instantly update the plots and pricing                           |
| **Convergence Plot**          | A chart visualizes how Monte Carlo estimates converge to the true price as the number of simulations increases |
| **Parameter Display**         | Displays current model parameters directly on the plot for quick reference                                     |

## Getting Started
#Prerequisites
Ensure you have Python 3.x and the following packages installed:
```bash
pip install numpy matplotlib scipy ipywidgets 
```

▶️ Usage

Run the Python file:
```bash
python main.py
```

Example output: 
Monte Carlo Price: 10.4387
Black-Scholes Price: 10.4506
The Monte Carlo estimate will fluctuate slightly around the Black–Scholes value depending on the number of simulations.

## 📊 Example Visualization

The script generates plots comparing:

1. Distribution of simulated terminal stock prices
2. Payoff histogram
3. Convergence of Monte Carlo price vs. Black–Scholes

## 📘 References

1. YouTube Tutorial on Option Pricing: youtube.com/watch?si=K4oM21d943e-OgPf&v=-1RYvajksjQ&feature=youtu.be 
2. Black & Scholes (1973): The Pricing of Options and Corporate Liabilities
