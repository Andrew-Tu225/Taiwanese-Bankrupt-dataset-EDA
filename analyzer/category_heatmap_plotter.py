import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def plot_category_heatmap(df:pd.DataFrame, categories:dict) -> None:
    for category, features in categories.items():

        cols = [col for col in features if col in df.columns]
        if len(cols) < 2:
            print("not enough features for heatmap")
            continue

        corr = df[cols].corr(method="pearson")

        plt.figure(figsize=(10, 6))
        sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f")
        plt.title(f"Correlation Heatmap: {category}")
        plt.tight_layout()
        plt.show()