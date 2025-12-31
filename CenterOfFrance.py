import json

with open("/Users/florianlerch/Downloads/fr.json", "r") as f:
    data = json.load(f)

# ---- Extract first polygon ring ----
geom = data["features"][0]["geometry"]
polygon = geom["coordinates"][0][0]

# Separate x and y arrays
x = [p[0] for p in polygon]   # longitudes
y = [p[1] for p in polygon]   # latitudes

# Close polygon
x.append(x[0])
y.append(y[0])

# ---- Shoelace area ----
A = 0
for i in range(len(x)-1):
    A += x[i] * y[i+1] - x[i+1] * y[i]
A *= 0.5

# ---- Centroid ----
Cx = 0
Cy = 0
for i in range(len(x)-1):
    cross = x[i] * y[i+1] - x[i+1] * y[i]
    Cx += (x[i] + x[i+1]) * cross
    Cy += (y[i] + y[i+1]) * cross

Cx /= (6 * A)
Cy /= (6 * A)

# ---- Print result ----
print("Centroid (longitude, latitude):")
print(f"({Cx}, {Cy})")
print()
print("Latitude:", Cy)
print("Longitude:", Cx)