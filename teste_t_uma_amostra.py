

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



gerando = np.random.normal(18, 4, size=1000) 
gerando




# %%


stats.ttest_1samp(gerando,10)


# %%
