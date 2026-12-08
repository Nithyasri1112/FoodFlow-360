import pandas as pd
import os


folder_path = r"C:\Users\nithy\Downloads\food-delivery-sample-database-100k-v2-csv"
files=os.listdir(folder_path)
# print(files)

# print("  DATASET REVIEW!  ")
# for file in files:
#     if file.endswith(".csv"):
#         path=os.path.join(folder_path, file)
#         df=pd.read_csv(path)


#         print(f"\nTable:{file}")
#         print("Rows and Columns:",df.shape)
#         print("Column names:",df.columns)

selected_tables = [
    "orders.csv",
    "users.csv",
    "restaurants.csv",
    "deliveries.csv",
    "reviews.csv",
    "order_items.csv",
    "menu_items.csv",
    "menu_categories.csv",
    "support_tickets.csv",
    "support_messages.csv"
]

for file in selected_tables:
    df=pd.read_csv(os.path.join(folder_path,file))
    missing = df.isnull().sum()
    if missing.sum() > 0:
        print("\nTable:", file)
        print(missing[missing > 0])


# for file in ["reviews.csv", "order_items.csv"]:
#     df = pd.read_csv(os.path.join(folder_path, file))
#     print("\nTable:", file)
#     column = "comment" if file == "reviews.csv" else "notes"
#     print("Missing:", df[column].isnull().sum())
#     print("Available:", df[column].notnull().sum())
#     print("\nSample available values:")
#     print(df[column].dropna().head())



# df = pd.read_csv(os.path.join(folder_path, "orders.csv"))
# print("Order Statuses:")
# print(df["status"].value_counts())
# print("\nUnique Statuses:")
# print(df["status"].unique())



# df = pd.read_csv(os.path.join(folder_path, "deliveries.csv"))
# print("Delivery Statuses:")
# print(df["status"].value_counts())
# print("\nUnique Statuses:")
# print(df["status"].unique())



# df = pd.read_csv(os.path.join(folder_path, "deliveries.csv"))
# print(df[["picked_up_at", "delivered_at"]].head())
# print("\nData types:")
# print(df[["picked_up_at", "delivered_at"]].dtypes)



# df["picked_up_at"] = pd.to_datetime(df["picked_up_at"])
# df["delivered_at"] = pd.to_datetime(df["delivered_at"])
# df["delivery_minutes"] = (
#     df["delivered_at"] - df["picked_up_at"]).dt.total_seconds() / 60
# print("Delivery Duration:")
# print(df["delivery_minutes"].head())
# print("\nDelivery Time Statistics:")
# print(df["delivery_minutes"].describe())



# print("Missing pickup times:", df["picked_up_at"].isnull().sum())
# print("Missing delivery times:", df["delivered_at"].isnull().sum())
# print(
#     "Invalid durations:",
#     (df["delivery_minutes"] <= 0).sum()
# )



# df = pd.read_csv(os.path.join(folder_path, "orders.csv"))
# print("Order Amount Statistics:")
# print(df["total_amount"].describe())
# print("\nMinimum Order Amount:", df["total_amount"].min())
# print("Maximum Order Amount:", df["total_amount"].max())
# print("Average Order Amount:", df["total_amount"].mean())



# df = pd.read_csv(os.path.join(folder_path, "orders.csv"))
# df["created_at"] = pd.to_datetime(df["created_at"])
# print("First Order Date:", df["created_at"].min())
# print("Last Order Date:", df["created_at"].max())
# print("\nDate Column Information:")
# print(df["created_at"].dtype)



# df = pd.read_csv(os.path.join(folder_path, "orders.csv"))
# # Convert date column
# df["created_at"] = pd.to_datetime(df["created_at"])
# # Extract year
# df["year"] = df["created_at"].dt.year
# # Count orders by year
# print("Orders by Year:")
# print(df["year"].value_counts().sort_index())



# df = pd.read_csv(os.path.join(folder_path, "orders.csv"))
# # Convert date column
# df["created_at"] = pd.to_datetime(df["created_at"])
# # Extract year and month
# df["year"] = df["created_at"].dt.year
# df["month"] = df["created_at"].dt.month
# # Monthly order count
# print("Orders by Month:")
# print(df["month"].value_counts().sort_index())



# df = pd.read_csv(os.path.join(folder_path, "orders.csv"))
# df["created_at"] = pd.to_datetime(df["created_at"])
# df["year"] = df["created_at"].dt.year
# df["month"] = df["created_at"].dt.month
# monthly_orders = df.groupby(
#     ["year", "month"]
# ).size().unstack(fill_value=0)
# print("Monthly Orders - Year-wise Comparison:")
# print(monthly_orders)



# import seaborn as sns
# import matplotlib.pyplot as plt
# monthly_data = monthly_orders.reset_index().melt(
#     id_vars="year",
#     var_name="month",
#     value_name="order_count"
# )
# plt.figure(figsize=(10, 5))
# sns.lineplot(
#     data=monthly_data,
#     x="month",
#     y="order_count",
#     hue="year",
#     marker="o"
# )
# plt.title("Monthly Order Trends: 2024 vs 2025")
# plt.xlabel("Month")
# plt.ylabel("Number of Orders")
# plt.xticks(range(1, 13))
# plt.grid(True)
# plt.tight_layout()
# plt.show()



import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import os
df = pd.read_csv(os.path.join(folder_path, "orders.csv"))
plt.figure(figsize=(10, 5))
sns.histplot(
    data=df,
    x="total_amount",
    bins=30,
    kde=True
)
plt.title("Distribution of Order Amounts")
plt.xlabel("Order Amount")
plt.ylabel("Number of Orders")
plt.tight_layout()
plt.show()