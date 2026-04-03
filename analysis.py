import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("C:/Users/pulig/OneDrive/Desktop/FUTURE_DS_02/customer_data.csv")

df['Join_Date'] = pd.to_datetime(df['Join_Date'])
df['Last_Active_Date'] = pd.to_datetime(df['Last_Active_Date'])

# Create Tenure column
df['Tenure_Days'] = (df['Last_Active_Date'] - df['Join_Date']).dt.days

churn_count = df['Churn'].value_counts()

print("===== CHURN COUNT =====")
print(churn_count)

plt.figure()
churn_count.plot(kind='bar')
plt.title("Churn Distribution")
plt.xlabel("Churn")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("churn_distribution.png")
plt.show()

sub_churn = pd.crosstab(df['Subscription_Type'], df['Churn'])

print("\n===== SUBSCRIPTION vs CHURN =====")
print(sub_churn)

sub_churn.plot(kind='bar', stacked=True)
plt.title("Subscription Type vs Churn")
plt.xlabel("Subscription Type")
plt.ylabel("Count")
plt.tight_layout()
plt.savefig("subscription_churn.png")
plt.show()

avg_spend = df.groupby('Churn')['Total_Spend'].mean()

print("\n===== AVG SPEND BY CHURN =====")
print(avg_spend)

plt.figure()
avg_spend.plot(kind='bar')
plt.title("Average Spend by Churn")
plt.xlabel("Churn")
plt.ylabel("Average Spend")
plt.tight_layout()
plt.savefig("spend_churn.png")
plt.show()

avg_tenure = df.groupby('Churn')['Tenure_Days'].mean()

print("\n===== AVG TENURE BY CHURN =====")
print(avg_tenure)

plt.figure()
avg_tenure.plot(kind='bar')
plt.title("Average Tenure by Churn")
plt.xlabel("Churn")
plt.ylabel("Days")
plt.tight_layout()
plt.savefig("tenure_churn.png")
plt.show()

