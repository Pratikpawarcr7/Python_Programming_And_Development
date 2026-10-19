import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

def main():
    df = pd.read_csv("iris.csv")

    sns.boxplot(x="species", y="petal length (cm)", data=df)

    plt.title("Marvellous Boxplot For Petal Length by Species")
    plt.xlabel("Species")
    plt.ylabel("Petal Length (cm)")

    plt.show()


if __name__ == "__main__":
    main()


