from generate import poisson_arrivals, regular_arrivals, bursty_arrivals
from measure import count_per_window, your_statistic  # use your new name

def main():
    rate, T, window, seed = 5, 1000, 1, 1
    generators = {
        "poisson": poisson_arrivals,
        "regular": regular_arrivals,
        "bursty": bursty_arrivals,
    }
    for name, generate in generators.items():
        # 1. make the times
        # 2. turn them into counts
        # 3. compute the statistic
        # 4. print name, number of events, statistic
        pass

if __name__ == "__main__":
    main()