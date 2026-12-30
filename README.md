# is-it-poisson
Tests a dataset and tells whether it is poisson. It only rejects.

generate.py is used to generate random time events of three types: poisson, regular(linear) and bursty

The functions in measure.py takes those generated times and convert it to create counts, time differences and then finally converted to a statistics result. 
stats = (mean - variance)*100/n

check.py uses the function from these two files to report the results, and as of now, it is working as expected, with poisson being close to 0, linear being 100 and bursty being negative.

Poisson is not exactly 0 due to some randomness. One gap is that, even if the statistics is close to 0, it may not be confirmed whether this is poisson, because even bursty arrivals could be randomly put together so that it's result is close to 0. Other random datasets and also have their mean and variance close to each other, which will give 0.

Our window size (in measure.py) impacts the count array, so our stats heavily depend on that parameter, and could give unexpected results.

## How to run
You need Python 3 and Git.

```
git clone https://github.com/aashish7542/is-it-poisson
cd is-it-poisson
pip install -r requirements.txt
python check.py
```
