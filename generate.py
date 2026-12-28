import numpy as np
import math

def poisson_arrivals(rate, T, seed):
    if rate <= 0 or T <= 0:
        raise ValueError("Rate and T must be positive.")
    
    rng = np.random.default_rng(seed)
    arrivals = []
    current_time = 0.0

    while True:
        inter_arrival_time = rng.exponential(1 / rate)
        current_time += inter_arrival_time
        if current_time > T:
            break
        arrivals.append(current_time)
    arrivals = np.array(arrivals)
    return arrivals

    

def regular_arrivals(rate, T, seed):
    if rate <= 0 or T <= 0:
        raise ValueError("Rate and T must be positive.")
    count = math.ceil(rate*T)
    n = np.arange(count)
    arrivals = n / rate
    return arrivals


def bursty_arrivals(rate, T, seed):
    pass


if __name__ == "__main__":
    # Example usage
    rate = 5  # events per unit time
    T = 10    # total time
    seed = 42 # random seed for reproducibility

    arrivals = regular_arrivals(1.3, 7.9, 42)
    print("Poisson Arrivals:", [f"{num:.2f}" for num in arrivals])

