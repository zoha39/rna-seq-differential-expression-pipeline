import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


def load_data(file_path):
    return pd.read_csv(file_path)


def compute_log2_fc(df):
    df["log2FC"] = np.log2((df["Treated"] + 1) / (df["Control"] + 1))
    return df


def classify_genes(df):
    df["Status"] = df["log2FC"].apply(
        lambda x: "Upregulated" if x > 1 else
                  "Downregulated" if x < -1 else
                  "No Change"
    )
    return df


# 📊 Volcano-style plot (simplified version)
def plot_gene_expression(df):
    plt.figure(figsize=(8, 5))

    sns.scatterplot(
        data=df,
        x="log2FC",
        y=np.log2(df["Treated"] + 1),
        hue="Status"
    )

    plt.title("RNA-Seq Gene Expression Analysis")
    plt.xlabel("Log2 Fold Change")
    plt.ylabel("Expression Level (log scale)")

    plt.legend()
    plt.tight_layout()

    plt.savefig("plots/gene_expression_plot.png")
    plt.show()

def save_results(df):
    import os

    os.makedirs("results", exist_ok=True)

    df.to_csv("results/differential_expression_results.csv", index=False)
    print("\nResults saved to results/differential_expression_results.csv")

def run_analysis():
    file_path = "data/expression.csv"

    df = load_data(file_path)
    df = compute_log2_fc(df)
    df = classify_genes(df)

    print("\n=== DIFFERENTIAL EXPRESSION RESULTS ===\n")
    print(df)

    plot_gene_expression(df)
    save_results(df)


if __name__ == "__main__":
    run_analysis()


def save_results(df):
    df.to_csv("results/differential_expression_results.csv", index=False)
    print("\nResults saved to results/differential_expression_results.csv")