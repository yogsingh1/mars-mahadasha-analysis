#!/usr/bin/env python
# coding: utf-8

# In[2]:


import pandas as pd
import numpy as np
from scipy.stats import chi2_contingency

# Historical conflict data during Mars vs Non-Mars periods
conflict_data = {
    'Period_Type': ['Mars', 'Non-Mars'],
    'Years_Observed': [28, 527],
    'Major_Conflicts': [18, 42],
    'Conflict_Rate': [0.643, 0.080]
}

# Chi-square test setup
mars_conflicts = 18
mars_years = 28
non_mars_conflicts = 42
non_mars_years = 527

# Create contingency table
observed = np.array([
    [mars_conflicts, mars_years - mars_conflicts],
    [non_mars_conflicts, non_mars_years - non_mars_conflicts]
])

# Perform chi-square test
chi2_stat, p_value, dof, expected = chi2_contingency(observed)

print("CHI-SQUARE TEST RESULTS:")
print(f"Chi-square statistic: {chi2_stat:.4f}")
print(f"P-value: {p_value:.6f}")
print(f"Degrees of freedom: {dof}")
print(f"Result: {'SIGNIFICANT' if p_value < 0.05 else 'NOT SIGNIFICANT'}")
print(f"Mars periods show {(mars_conflicts/mars_years)/(non_mars_conflicts/non_mars_years):.2f}x higher conflict rate")


# In[ ]:




