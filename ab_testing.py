import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("ab_test_data.csv")

df["Bounce_Rate"] = (df["Bounces"] / df["Visitors"]) * 100
df["Conversion_Rate"] = (df["Conversions"] / df["Visitors"]) * 100

print(df)

metrics = ["Bounce_Rate", "Conversion_Rate"]

plt.figure(figsize=(8,5))

x = range(len(metrics))

plt.bar(
    [i - 0.2 for i in x],
    [df.loc[0, "Bounce_Rate"], df.loc[0, "Conversion_Rate"]],
    width=0.4,
    label="Version A"
)

plt.bar(
    [i + 0.2 for i in x],
    [df.loc[1, "Bounce_Rate"], df.loc[1, "Conversion_Rate"]],
    width=0.4,
    label="Version B"
)

plt.xticks(x, ["Bounce Rate", "Conversion Rate"])
plt.ylabel("Percentage")
plt.title("A/B Testing Results - Internee.pk Homepage")
plt.legend()

plt.tight_layout()
plt.savefig("results.png")

plt.show()