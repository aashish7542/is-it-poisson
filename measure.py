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

def mean_var_gap_percentage(counts):
     """Return (mean - variance) as a percentage of the mean of counts.

    For Poisson data the mean equals the variance, so:
      near 0   : consistent with Poisson (some random wobble is normal)
      positive : variance < mean, counts too even (regular)
      negative : variance > mean, counts too spread out (bursty)

    Returns np.nan if the mean is 0 (no events).
    """
     _mean = np.mean(counts)
     _var = np.var(counts)
     if _mean != 0:
             percentage_difference = (_mean - _var) * 100 / _mean 
     else:
             return np.nan
     return percentage_difference
     


