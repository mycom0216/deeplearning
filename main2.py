import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
# # print(np.array([1, 2, 3]) + 10)

# # zeros_arr = np.zeros(4)
# # seq_arr = np.arange(8)
# # matrix = seq_arr.reshape(2, 4)

# # # arr = np.ones((10, 10, 10), dtype=np.uint)

# # print()

# # arr = np.array([[1, 2, 3],
# #                [4, 5, 6]])

# # print(arr[0, 1])
# # print(arr[:, 2])
# # print(arr.sum(axis=1))
# # print(arr.mean(axis=1))
# # print(arr.max(axis=1))

# # arr = np.array([[1, 2], [3, 4]])
# # np.insert(arr, 1, 10, axis=0)
# # print(arr)

# # arr = np.array([1, 2, 3, 4, 5])
# # mask = arr > 3

# # print(mask)

# # print(arr[mask])

# df = pd.read_csv("./data/titanic.csv", encoding="utf-8", index_col=0)
# # print(df)

# print(df["Name"])

# print(df.loc[1])

# print(df.iloc[0])

# mask = df["Sex"] == "male"

# male_df = df[mask]

# mask = df["Sex"] == "female"

# female_df = df[mask]

# # print(df["Sex"].unique())

# female_mask = df["Sex"] == "female"
# female_df = df[female_mask]
# print(female_df)

# summary = df.describe()
# print(summary)

# def applier(row):
#     if row["Sex"] == "male":
#         row["Sex"] = 1
#     else:
#         row["Sex"] = 0
#     return row

# df = df.apply(applier, axis=1)
# print(df)

x = np.arange(50)
y = np.arange(50)

y = y + np.random.normal(1, 1, 50)

plt.plot(x, y, color = "r", label="Data1")
plt.title("Trend Analysis")
plt.xlabel("Time")
plt.ylabel("Value")
plt.legend()
plt.show()

# plt.hist(df["Age"], bins=20,
#         color="#1E88E5", edgecolor = "#FFFFFF")
# plt.show()
