import math
import numpy as np

def count_per_window(times, T, window):
    #window_count = math.ceil(T / window)
    window_count = math.floor(T / window)
    counts = np.zeros(window_count, dtype = int)
    for i in times:
        if i < 0 or i >= T:
            raise ValueError("All times must be in the range [0, T).")
        k = int(i // window)
        #counts[k] += 1
        if k < window_count:
            counts[k] += 1
    return counts
        
def interarrival_times(times):
    return np.diff(np.array(times))

def your_statistic(counts):
    _mean = np.mean(np.array(counts))
    _var = np.var(np.array(counts))
    if _mean != 0:
        percentage_difference = (_mean - _var) * 100 / _mean
    else:
        percentage_difference = 0
    return percentage_difference



