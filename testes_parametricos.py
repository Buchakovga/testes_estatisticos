

# %% 


import scipy.stats as stats


# %%


import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import statsmodels as statsmodels
from scipy.stats import chi2_contingency
from statsmodels.stats.contingency_tables import mcnemar
from statsmodels.formula.api import ols
from statsmodels.stats.anova import anova_lm

# %%


x = np.random.normal(size=1000) 

# %%

W =  np.random.uniform(size=2300)

# %%

# como o n é maior que 30, pode optar pelo teste KS
# H0: amostra provém de uma população normal
# H1: amostra nao provém de uma população normal
stats.kstest(x,'norm')
# note que pelo p-valor não rejeito H0, ou seja, meus dados seguem uma normal


# %%
