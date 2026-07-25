import matplotlib.pyplot as plt

avg_sales = df.groupby("Tenure")["TotalSales"].mean()

plt.figure(figsize=(8,5))
plt.plot(avg_sales.index, avg_sales.values, marker='o', linestyle='-')

plt.title("Average TotalSales by Tenure")
plt.xlabel("Tenure (Years in Business)")
plt.ylabel("Average TotalSales")
plt.grid(True)

plt.show()