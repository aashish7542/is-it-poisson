import numpy as np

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
    return arrivals

    

def regular_arrivals(rate, T, seed):
    pass


def bursty_arrivals(rate, T, seed):
    pass

