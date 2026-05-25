import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from sklearn.cluster import KMeans
from sklearn.preprocessing import MinMaxScaler


baca = pd.read_csv("Iris.csv")

print("===== DATA AWAL =====")
print(baca.head())

print("\n===== INFO DATASET =====")
print(baca.info())


baca = baca.drop(["Id", "Species"], axis=1)


baca_x = baca[["PetalLengthCm", "PetalWidthCm"]]

print("\n===== FITUR =====")
print(baca_x.head())


plt.figure(figsize=(8,6))

plt.scatter(
    baca["PetalLengthCm"],
    baca["PetalWidthCm"],
    c="red",
    alpha=0.5
)

plt.xlabel("Petal Length")
plt.ylabel("Petal Width")
plt.title("Sebaran Data Iris")
plt.show()


x_array = np.array(baca_x)

scaler = MinMaxScaler()
x_scaled = scaler.fit_transform(x_array)


kmeans = KMeans(
    n_clusters=3,
    random_state=42
)

kmeans.fit(x_scaled)

baca["cluster"] = kmeans.labels_

print("\n===== HASIL CLUSTER =====")
print(baca.head())


plt.figure(figsize=(8,6))

plt.scatter(
    baca["PetalLengthCm"],
    baca["PetalWidthCm"],
    c=baca["cluster"],
    cmap="viridis"
)

centroid = scaler.inverse_transform(
    kmeans.cluster_centers_
)

plt.scatter(
    centroid[:,0],
    centroid[:,1],
    s=300,
    c="red",
    marker="X",
    label="Centroid"
)

plt.xlabel("Petal Length")
plt.ylabel("Petal Width")
plt.title("K-Means Clustering Iris Dataset")
plt.legend()

plt.show()


baca.to_csv(
    "hasil_kmeans_iris.csv",
    index=False
)

print("\nFile hasil_kmeans_iris.csv berhasil dibuat!")