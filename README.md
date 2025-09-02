# Bankruptcy Prediction Analysis

## 1. Introduction / Dataset Info
- Dataset source: *(https://archive.ics.uci.edu/dataset/572/taiwanese+bankruptcy+prediction)*  
- Number of samples: *(6819)*  
- Number of features: *(95)*  
- Target variable: **Bankrupt (1) vs Non-Bankrupt (0)**  
- Goal: Analyze financial ratios to identify the most important factors linked to bankruptcy and what category should firm focus on to minimize the chance of bankruptcy

---

## 2. Target Distribution
![Target Distribution](images/target_distribution.png)

- In the dataset, there's around 3% of bankrupt data and 97% of data from the non-bankrupt firms.  

---

## 3. Feature Categories  

Based on the features in this dataset, we can categorize features into four categories(Leverage, Profitability, Efficiency, Liquidity).
Since the amount of features are too large, I choose the features from 10 most correlated and 10 most not correlated for further analysis.

Most correlated features:
![Most correlated features](images\most_correlated_features.png)

Most uncorrelated features
![Most uncorrelated features](images\most_uncorrelated_features.png)

We can then categorize these features into categories:

**Liquidity**: current_liability_to_current_assets, current_liabilities/equity, working_capital_to_total_assets,  current_liability_to_assets

**Profitability**:net_income_to_total_assets, roa(a)_before_interest_and_%_after_tax, roa(b)_before_interest_and_depreciation_after_tax, roa(c)_before_interest_and_depreciation_before_interest, persistent_eps_in_the_last_four_seasons,
net_profit_before_tax/paid-in_capital,
per_share_net_profit_before_tax_(yuan_¥), total_expense/assets

**Leverage**: debt_ratio_%, net_worth/assets, retained_earnings_to_total_assets, borrowing_dependency, current_liabilities/equity, liability-assets_flag,equity_to_long-term_liability

By running the heatmap of each category, we see some features are extremely correlated and may be collinearity, so we can only leave one of them

**Leverage Heatmap**
![heatmap of category leverage](images\leverage_heatmap.png)

For Liquidity, there are not two or more features that are extremely correlated with each others, so we will keep all features

**Profitability Heatmap**
![heatmap of category profitability](images\profitability_heatmap.png)

For Profitability, we see the high correlation in first four features(net_income_to_total_assets, roa(a), roa(b), roa(c)) and in features(persistent_eps_in_the_last_four_seasons, net_profit_before_tax/paid-in_capital , per_share_net_profit_before_tax_(yuan_¥)). We will keep net_income_to_total_assets and persistent_eps_in_the_last_four_seasons and total_expenses/assets in this column

**liquidity Heatmap**
![heatmap of category leverage](images\liquidity_heatmap.png)

For leverage, the features with high correlation are borrowing_dependency and current_liabilities/equity, and we will drop the current_liabilities/equity and keep the rest of the features in this categories

After these processing of cleaning, we have these final features in each category to analyze on:

```python
cleaned_categories = {
    "Liquidity": [
        "current_liability_to_assets",
        "current_liability_to_current_assets",
        "working_capital_to_total_assets",
        "current_liabilities/equity"
    ],
    "Profitability": [
        "net_income_to_total_assets",
        "persistent_eps_in_the_last_four_seasons",
        "total_expense/assets"
    ],
    "Leverage": [
        "debt_ratio_%",
        "net_worth/assets",
        "retained_earnings_to_total_assets",
        "borrowing_dependency",
        "liability-assets_flag",
        "equity_to_long-term_liability"
    ],
}
```
---

## 4. Analysis

### Liquidity
![current_liability_to_assets boxplot](images\current_liability_to_assets_boxplot.png)
![current_liability_to_current_assets boxplot](images\current_liability_to_current_assets_boxplot.png)
![working_capital_to_total_assets boxplot](images\working_capital_to_total_assets_boxplot.png)
![current_liabilities/equity boxplot](images\current_liabilities_boxplot.png)


| Feature                           | Group        | Mean    | Median  | Std Dev  | Min      | Max      |
|-----------------------------------|--------------|---------|---------|----------|----------|----------|
| current_liability_to_assets       | Bankrupt     | 0.1442  | 0.1456  | 0.0579   | 0.0052   | 0.3431   |
|                                   | Non-bankrupt | 0.0889  | 0.0811  | 0.0490   | 0.0000   | 1.0000   |
| current_liability_to_current_assets | Bankrupt     | 0.0604  | 0.0477  | 0.0469   | 0.0025   | 0.4607   |
|                                   | Non-bankrupt | 0.0305  | 0.0271  | 0.0297   | 0.0000   | 1.0000   |
| working_capital_to_total_assets   | Bankrupt     | 0.7517  | 0.7529  | 0.0606   | 0.4942   | 0.9440   |
|                                   | Non-bankrupt | 0.8162  | 0.8118  | 0.0579   | 0.0000   | 1.0000   |
| current_liabilities/equity        | Bankrupt     | 0.3428  | 0.3355  | 0.0649   | 0.0000   | 1.0000   |
|                                   | Non-bankrupt | 0.3310  | 0.3296  | 0.0066   | 0.1538   | 0.5366   |


From the graph, we see bankrupt firm tend to have higher current liability to assets and lower working capital than non-bankrupt firms. This result makes sense and show relatively high liability is the risk for bankrupt. High liability to assets also results in lower working capital, which can also be indication for bankruptcy.

### Profitability
![net_income_to_total_assets boxplot](images\net_income_to_total_assets_boxplot.png)
![persistent_eps_in_the_last_four_seasons boxplot](images\persist_eps_last_four_season_boxplot.png)
![total_expense/assets boxplot](images\total_expense_boxplot.png)


| Feature                              | Group        | Mean    | Median  | Std Dev  | Min      | Max      |
|--------------------------------------|--------------|---------|---------|----------|----------|----------|
| net_income_to_total_assets           | Bankrupt     | 0.7381  | 0.7663  | 0.0811   | 0.4118   | 0.8191   |
|                                      | Non-bankrupt | 0.8101  | 0.8115  | 0.0360   | 0.0000   | 1.0000   |
| persistent_eps_in_the_last_four_seasons | Bankrupt     | 0.1888  | 0.1959  | 0.0307   | 0.0000   | 0.2525   |
|                                      | Non-bankrupt | 0.2301  | 0.2251  | 0.0325   | 0.0786   | 1.0000   |
| total_expense/assets                 | Bankrupt     | 0.0499  | 0.0320  | 0.0544   | 0.0043   | 0.4635   |
|                                      | Non-bankrupt | 0.0285  | 0.0225  | 0.0255   | 0.0000   | 1.0000   |


From the graph, we see the bankrupt firms tend to be less profitable with higher expense, which indicate bankrupt firms make less money. Thus, profitability and expense should be considered when evaluating the risk of bankruptcy of the firm

### Leverage
![debt_ratio_% boxplot](images\debt_ratio_percent_boxplot.png)
![net_worth/assets boxplot](images\net_worth_boxplot.png)
![retained_earnings_to_total_assets boxplot](images\retained_earning_boxplot.png)
![borrowing_dependency boxplot](images\borrowing_dependency_boxplot.png)
![liability-assets_flag boxplot](images\liability_assets_boxplot.png)
![equity_to_long-term_liability boxplot](images\equity_to_long_term_liability_boxplot.png)


| Feature                           | Group        | Mean    | Median  | Std Dev  | Min      | Max      |
|-----------------------------------|--------------|---------|---------|----------|----------|----------|
| debt_ratio_%                      | Bankrupt     | 0.1870  | 0.1874  | 0.0562   | 0.0011   | 0.5254   |
|                                   | Non-bankrupt | 0.1107  | 0.1094  | 0.0521   | 0.0000   | 1.0000   |
| net_worth/assets                  | Bankrupt     | 0.8130  | 0.8126  | 0.0562   | 0.4746   | 0.9989   |
|                                   | Non-bankrupt | 0.8893  | 0.8906  | 0.0521   | 0.0000   | 1.0000   |
| retained_earnings_to_total_assets | Bankrupt     | 0.9042  | 0.9129  | 0.0352   | 0.7292   | 0.9552   |
|                                   | Non-bankrupt | 0.9357  | 0.9381  | 0.0245   | 0.0000   | 1.0000   |
| borrowing_dependency              | Bankrupt     | 0.3904  | 0.3827  | 0.0728   | 0.0000   | 1.0000   |
|                                   | Non-bankrupt | 0.3741  | 0.3725  | 0.0095   | 0.1871   | 0.8874   |
| liability-assets_flag             | Bankrupt     | 0.0273  | 0.0000  | 0.1632   | 0.0000   | 1.0000   |
|                                   | Non-bankrupt | 0.0003  | 0.0000  | 0.0174   | 0.0000   | 1.0000   |
| equity_to_long-term_liability     | Bankrupt     | 0.1305  | 0.1179  | 0.0800   | 0.0000   | 0.9221   |
|                                   | Non-bankrupt | 0.1151  | 0.1122  | 0.0132   | 0.1109   | 1.0000   |


Bankrupt firms are shown to have higher debt ratio and lower net worth and retained earning rate. The higher debt ratio certainly lead to lower net worth, so this also indicates the debt ratio should be considered for the risk of bankrupt


---
By the calculation of p value(the significance of feature between bankrupt and non-bankrupt), all features above have value significantly lower 1e^-10, which indicate there are a strong difference of these features between bankrupt and non-bankrupt firms.

## 5. Key Insights / Summary
By using cohens_d to calculate the standard deviation between bankrupt and non-bankrupt firms of three categories, we get to the conclusion that
profitability category has the highest standard deviation. Therefore, profitability(including net income, persist eps, total expense, etc) should be the most important factor for the firm to consider in order to minimize the chance for going bankrupt.
