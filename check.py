from generate import poisson_arrivals, regular_arrivals, bursty_arrivals
from measure import count_per_window, mean_var_gap_percentage

def main():
    rate, T, window, seed = 3, 100, 2, 45
    generators = {
        "poisson": poisson_arrivals,
        "regular": regular_arrivals,
        "bursty": bursty_arrivals,
    }
    for name, generate in generators.items():
        # 1. make the times
        times = generate(rate, T, seed)
        # 2. turn them into counts
        counts = count_per_window(times, T, window)
        # 3. compute the statistic
        result = mean_var_gap_percentage(counts)
        # 4. print name, number of events, statistic
        print(f"Name: {name}, number of events: {len(times)}, statistic: {result:.2f}")

if __name__ == "__main__":
    main()