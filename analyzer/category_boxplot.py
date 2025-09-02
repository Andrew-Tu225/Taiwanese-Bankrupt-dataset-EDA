import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

def boxplot_by_category(df:pd.DataFrame, categories:dict, category:str, target="bankrupt"):
    for feature in categories[category]:
        plt.figure(figsize=(10, 6))
        sns.boxplot(x=target, y=feature, data=df)
        plt.title(f"box plot of {feature}")
        plt.xlabel(feature)
        plt.ylabel("Frequency")
        plt.show()