import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.preprocessing import LabelEncoder
import joblib
import json

# ================================================
# SYNTHETIC TRAINING DATA
# Based on published Ghanaian agricultural research:
# - Wongnaa et al. (2023) - Tomato loss rates
# - MoFA Ghana SRID - Maize and Yam loss data
# - FAO Ghana post-harvest studies
# ================================================

np.random.seed(42)

crops = ["Maize", "Tomatoes", "Yam"]
regions = [
    "Ahafo", "Ashanti", "Bono", "Bono East", "Central",
    "Eastern", "Greater Accra", "North East", "Northern",
    "Oti", "Savannah", "Upper East", "Upper West",
    "Volta", "Western", "Western North"
]
storage_methods = ["Open Air", "Sack / Bag", "Warehouse", "Cold Storage"]

# Research-backed base loss rates per crop
# Source: MoFA SRID, Wongnaa et al. 2023, FAO Ghana
base_loss = {"Maize": 0.30, "Tomatoes": 0.42, "Yam": 0.35}

# Storage impact multipliers
# Source: MoFA Ghana post-harvest guidelines
storage_factor = {
    "Open Air": 1.5,
    "Sack / Bag": 1.2,
    "Warehouse": 0.6,
    "Cold Storage": 0.25
}

# Regional climate impact on loss
# Northern/Savannah regions: higher heat = faster loss
# Coastal regions: humidity = faster loss for some crops
regional_factor = {
    "Ahafo": 1.00, "Ashanti": 0.98, "Bono": 1.02,
    "Bono East": 1.03, "Central": 1.05, "Eastern": 1.00,
    "Greater Accra": 1.06, "North East": 1.08, "Northern": 1.07,
    "Oti": 1.04, "Savannah": 1.09, "Upper East": 1.08,
    "Upper West": 1.07, "Volta": 1.05, "Western": 1.06,
    "Western North": 1.04
}

records = []

# Generate 3,000 realistic training samples
for _ in range(3000):
    crop = np.random.choice(crops)
    region = np.random.choice(regions)
    storage = np.random.choice(storage_methods)
    days = np.random.randint(0, 61)
    quantity = np.random.randint(50, 5000)

    # Loss calculation based on research parameters
    days_factor = 1 + (days / 60)
    loss_rate = (
        base_loss[crop] *
        storage_factor[storage] *
        days_factor *
        regional_factor[region]
    )

    # Add realistic noise (farmers face variable conditions)
    noise = np.random.normal(0, 0.03)
    loss_rate = np.clip(loss_rate + noise, 0.02, 0.95)

    records.append({
        "crop": crop,
        "region": region,
        "storage_method": storage,
        "days_since_harvest": days,
        "quantity_kg": quantity,
        "loss_rate": round(loss_rate, 4)
    })

df = pd.DataFrame(records)

print(f"Dataset created: {len(df)} samples")
print(f"\nAverage loss rates by crop:")
print(df.groupby("crop")["loss_rate"].mean().round(3))
print(f"\nAverage loss rates by storage:")
print(df.groupby("storage_method")["loss_rate"].mean().round(3))

# ================================================
# ENCODE CATEGORICAL FEATURES
# ================================================
le_crop = LabelEncoder()
le_region = LabelEncoder()
le_storage = LabelEncoder()

df["crop_enc"] = le_crop.fit_transform(df["crop"])
df["region_enc"] = le_region.fit_transform(df["region"])
df["storage_enc"] = le_storage.fit_transform(df["storage_method"])

# Save encoders for use in app
encoders = {
    "crop_classes": le_crop.classes_.tolist(),
    "region_classes": le_region.classes_.tolist(),
    "storage_classes": le_storage.classes_.tolist()
}
with open("encoders.json", "w") as f:
    json.dump(encoders, f)

# ================================================
# TRAIN RANDOM FOREST MODEL
# ================================================
features = ["crop_enc", "region_enc", "storage_enc",
            "days_since_harvest", "quantity_kg"]
target = "loss_rate"

X = df[features]
y = df[target]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = RandomForestRegressor(
    n_estimators=200,
    max_depth=10,
    min_samples_split=5,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# ================================================
# EVALUATE MODEL
# ================================================
y_pred = model.predict(X_test)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"\n{'='*40}")
print(f"MODEL PERFORMANCE:")
print(f"Mean Absolute Error : {mae:.4f} ({mae*100:.2f}%)")
print(f"R² Score            : {r2:.4f}")
print(f"{'='*40}")

# Feature importance
importances = pd.DataFrame({
    "Feature": features,
    "Importance": model.feature_importances_
}).sort_values("Importance", ascending=False)
print(f"\nFeature Importances:")
print(importances.to_string(index=False))

# Save model
joblib.dump(model, "harvest_model.pkl")
print(f"\nModel saved as harvest_model.pkl")
print(f"Encoders saved as encoders.json")
print(f"\nHarvestGuard ML Model is ready!")