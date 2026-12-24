import numpy as np
from sklearn.cluster import KMeans

# Unsupervised Learning: unlabeled data grouped into clusters
data_points = np.array([
    [1.0, 2.0],
    [1.5, 1.8],
    [2.0, 2.2],
    [8.0, 8.0],
    [8.5, 8.2],
    [9.0, 9.0],
])

model = KMeans(n_clusters=2, n_init=10, random_state=42)
model.fit(data_points)

print("Cluster labels:", model.labels_)
print("Cluster centers:\n", model.cluster_centers_)
print("Predicted cluster for [2.5, 2.0]:", model.predict(np.array([[2.5, 2.0]]))[0])
