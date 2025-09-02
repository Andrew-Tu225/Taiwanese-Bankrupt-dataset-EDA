import pandas as pd


def print_category_summary_table(df:pd.DataFrame, features:list, target="bankrupt") -> pd.DataFrame:
    summary_table = []
    for feature in features:
        for group in df[target].unique():
            stats = df[df[target]==group][feature].describe()
            summary_table.append({
                "Feature": feature,
                "Group": "Bankrupt" if group==1 else "Non-bankrupt",
                "Mean": stats["mean"],
                "Median": df[df[target]==group][feature].median(),
                "Std Dev": stats["std"],
                "Min": stats["min"],
                "Max": stats["max"]
            })
    
    print(pd.DataFrame(summary_table))