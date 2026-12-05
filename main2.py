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

# 여기서부터 실제로 실행된다. 위 주석은 NumPy 인덱싱과 pandas 행 선택을 따로 연습하는 예이고, 현재 실행에는 Titanic CSV가 필요하지 않다.
# x와 y를 모두 길이 50의 배열로 만들면 x[i]와 y[i]를 한 점으로 대응시킬 수 있다.
x = np.arange(50)
y = np.arange(50)

# 평균 1, 표준편차 1인 정규분포 표본 50개를 만들어 y의 각 원소에 하나씩 더한다. 난수 시드를 고정하지 않아 실행할 때마다 곡선이 조금 달라진다.
y = y + np.random.normal(1, 1, 50)

# 이 코드는 모델을 학습시키는 대신 노이즈를 더한 선형 추세를 그리는 시각화 예제다. label은 실제로 legend()를 호출해야 범례에 나타난다.
plt.plot(x, y, color = "r", label="Data1")
plt.title("Trend Analysis")
plt.xlabel("Time")
plt.ylabel("Value")
plt.legend()
plt.show()

# plt.hist(df["Age"], bins=20,
#         color="#1E88E5", edgecolor = "#FFFFFF")
# plt.show()
