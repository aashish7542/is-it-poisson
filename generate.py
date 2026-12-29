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
        if current_time >= T:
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


def bursty_arrivals(rate, T, seed, cluster_size=20, cluster_fraction=0.5):
    if rate <= 0 or T <= 0:
        raise ValueError("Rate and T must be positive.")
    rng = np.random.default_rng(seed)

    # split the total into clustered and background events
    total = math.ceil(rate * T)
    n_clustered = int(total * cluster_fraction)
    n_background = total - n_clustered

    # pick cluster centers, then scatter events tightly around them
    n_clusters = max(1, n_clustered // cluster_size)
    centers = rng.uniform(0, T, size=n_clusters)
    chosen = rng.choice(centers, size=n_clustered)
    clustered = rng.normal(loc=chosen, scale=1 / rate)

    background = rng.uniform(0, T, size=n_background)

    arrivals = np.concatenate([clustered, background])
    arrivals = np.mod(arrivals, T)        # wrap strays back into range
    arrivals = arrivals[arrivals < T]     # guard against rounding
    return np.sort(arrivals)
    


if __name__ == "__main__":
    # Example usage
    rate = 5  # events per unit time
    T = 10    # total time
    seed = 42 # random seed for reproducibility

    arrivals = bursty_arrivals(1.3, 25, 42, 20, 0.5)
    print("Bursty Arrivals:", [f"{num:.2f}" for num in arrivals])

