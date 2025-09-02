import pandas as pd
import numpy as np
from scipy.stats import shapiro, ttest_ind, mannwhitneyu

def feature_statistical_analysis_by_group(bankrupt_df:pd.DataFrame, non_bankrupt_df:pd.DataFrame, feature:str):
    bankrupt_sample = bankrupt_df.sample(min(len(bankrupt_df), 500), random_state=42)
    non_bankrupt_sample = non_bankrupt_df.sample(min(len(non_bankrupt_df), 500), random_state=42)

    # Normality test
    p_bankrupt = shapiro(bankrupt_sample)[1] if len(bankrupt_sample) > 3 else np.nan
    p_non_bankrupt = shapiro(non_bankrupt_sample)[1] if len(non_bankrupt_sample) > 3 else np.nan


    if p_bankrupt > 0.05 and p_non_bankrupt > 0.05:
        #data is distributed normally
        test_name = "Welch's t-test"
        stat, p_val = ttest_ind(bankrupt_df[feature], non_bankrupt_df[feature], equal_var=False)
    else:
        #data is not distributed normally
        test_name = "Mann–Whitney U"
        stat, p_val = mannwhitneyu(bankrupt_df[feature], non_bankrupt_df[feature])

    print(f"\n===== {feature} =====")
    print(f"Normality p-values: bankrupt={p_bankrupt:.3e}, non-bankrupt={p_non_bankrupt:.3e}")
    print(f"Chosen test: {test_name}")
    print(f"p-value={p_val:.3e}")
    print(f"Means: bankrupt={bankrupt_df[feature].mean():.3f}, non-bankrupt={non_bankrupt_df[feature].mean():.3f}")
    print(f"Medians: bankrupt={bankrupt_df[feature].median():.3f}, non-bankrupt={non_bankrupt_df[feature].median():.3f}")


def statistical_analysis_on_df(bankrupt_df:pd.DataFrame, non_bankrupt_df:pd.DataFrame, target="bankrupt"):
    bankrupt_sample = bankrupt_df.sample(min(len(bankrupt_df), 500), random_state=42)
    non_bankrupt_sample = non_bankrupt_df.sample(min(len(non_bankrupt_df), 500), random_state=42)

    # Normality test
    p_bankrupt = shapiro(bankrupt_sample)[1] if len(bankrupt_sample) > 3 else np.nan
    p_non_bankrupt = shapiro(non_bankrupt_sample)[1] if len(non_bankrupt_sample) > 3 else np.nan


    if p_bankrupt > 0.05 and p_non_bankrupt > 0.05:
        #data is distributed normally
        test_name = "Welch's t-test"
        stat, p_val = ttest_ind(bankrupt_df, non_bankrupt_df, equal_var=False)
    else:
        #data is not distributed normally
        test_name = "Mann–Whitney U"
        stat, p_val = mannwhitneyu(bankrupt_df, non_bankrupt_df)

    significant_output_index = np.where(p_val < 1e-10)[0]
    significant_features = bankrupt_df.columns[significant_output_index]


    print(f"Chosen test: {test_name}")
    print(f"significant features = {significant_features}")