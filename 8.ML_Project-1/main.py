import pandas as pd
import matplotlib.pyplot as plt
import pickle

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression


# ============================================================
# 1. READ CSV FILE
# ============================================================

file_path = "dataset.csv"

try:
    df = pd.read_csv(file_path, header=None)
except Exception as e:
    print("Error while reading dataset.csv:", e)
    exit()


print("\n================================================")
print("RAW CSV DATA")
print("================================================")
print(df)
print("\nRaw Shape:", df.shape)


# ============================================================
# 2. HANDLE CSV FORMAT
# ============================================================

# If pandas reads the complete CSV row as ONE column,
# split it using comma.

if df.shape[1] == 1:

    print("\nCSV detected as one column.")
    print("Splitting using comma...")

    df = df[0].astype(str).str.split(",", expand=True)


# ============================================================
# 3. CHECK NUMBER OF COLUMNS
# ============================================================

print("\nColumns detected:", df.shape[1])

if df.shape[1] < 5:

    print("\nERROR!")
    print("CSV must contain 5 columns:")
    print("area, bedrooms, bathrooms, age, price")

    print("\nYour CSV currently contains:")

    print(df)

    exit()


# If there are more than 5 columns, use first 5
df = df.iloc[:, :5]


# ============================================================
# 4. SET COLUMN NAMES
# ============================================================

df.columns = [
    "area",
    "bedrooms",
    "bathrooms",
    "age",
    "price"
]


# ============================================================
# 5. REMOVE HEADER ROW IF PRESENT
# ============================================================

print("\nBefore removing header:")

print(df.head())


# Convert first column to string and check header

if str(df.iloc[0]["area"]).strip().lower() == "area":

    print("\nHeader row detected. Removing header...")

    df = df.iloc[1:].reset_index(drop=True)


# ============================================================
# 6. CLEAN DATA
# ============================================================

# Remove spaces

for column in df.columns:

    df[column] = (
        df[column]
        .astype(str)
        .str.strip()
        .str.replace('"', '', regex=False)
        .str.replace("'", "", regex=False)
    )


# ============================================================
# 7. CONVERT COLUMNS TO NUMERIC
# ============================================================

for column in [
    "area",
    "bedrooms",
    "bathrooms",
    "age",
    "price"
]:

    df[column] = pd.to_numeric(
        df[column],
        errors="coerce"
    )


# ============================================================
# 8. SHOW DATA AFTER CONVERSION
# ============================================================

print("\n================================================")
print("DATA AFTER CLEANING")
print("================================================")

print(df)

print("\nShape:", df.shape)

print("\nMissing values:")

print(df.isnull().sum())


# ============================================================
# 9. REMOVE ONLY INVALID ROWS
# ============================================================

df = df.dropna(
    subset=[
        "area",
        "bedrooms",
        "bathrooms",
        "age",
        "price"
    ]
)


df = df.reset_index(drop=True)


print("\n================================================")
print("FINAL DATASET")
print("================================================")

print(df)

print("\nFinal Shape:", df.shape)


# ============================================================
# 10. CHECK DATASET SIZE
# ============================================================

if len(df) < 2:

    print("\nERROR: Dataset contains less than 2 valid rows.")

    print("\nPlease make sure dataset.csv looks like:")

    print("""
area,bedrooms,bathrooms,age,price
1500,3,2,10,4500000
1800,3,2,5,5500000
2200,4,3,8,7000000
2500,4,3,4,8500000
3000,5,4,2,11000000
3500,5,4,3,13000000
4000,6,5,1,16000000
4500,6,5,2,18000000
5000,7,6,1,22000000
5500,7,6,3,24000000
6000,8,7,2,27000000
6500,8,7,1,30000000
7000,8,8,1,33000000
""")

    exit()


# ============================================================
# 11. CHECK DUPLICATES
# ============================================================

print("\nDuplicate records:")

print(df.duplicated().sum())


df = df.drop_duplicates()


# ============================================================
# 12. BASIC INFORMATION
# ============================================================

print("\n================================================")
print("DATASET INFORMATION")
print("================================================")

print(df.head())

print("\nShape:")
print(df.shape)

print("\nDescription:")
print(df.describe())


# ============================================================
# 13. EDA
# ============================================================

plt.figure(figsize=(10, 6))

plt.scatter(
    df["area"],
    df["price"]
)

plt.xlabel("Area")

plt.ylabel("House Price")

plt.title("Area vs House Price")

plt.grid(True)

plt.show()


# ============================================================
# 14. DEFINE X AND Y
# ============================================================

x = df[
    [
        "area",
        "bedrooms",
        "bathrooms",
        "age"
    ]
]

y = df["price"]


print("\n================================================")
print("X DATA")
print("================================================")

print(x)

print("\n================================================")
print("Y DATA")
print("================================================")

print(y)


# ============================================================
# 15. TRAIN TEST SPLIT
# ============================================================

x_train, x_test, y_train, y_test = train_test_split(

    x,

    y,

    test_size=0.2,

    random_state=42
)


print("\n================================================")
print("TRAIN TEST SPLIT")
print("================================================")

print("X_Train:", x_train.shape)

print("X_Test:", x_test.shape)

print("Y_Train:", y_train.shape)

print("Y_Test:", y_test.shape)


# ============================================================
# 16. CREATE MODEL
# ============================================================

model = LinearRegression()


# ============================================================
# 17. TRAIN MODEL
# ============================================================

model.fit(
    x_train,
    y_train
)


print("\n================================================")
print("MODEL TRAINED")
print("================================================")

print("Model trained successfully!")


# ============================================================
# 18. MAKE PREDICTIONS
# ============================================================

y_predictions = model.predict(
    x_test
)


print("\n================================================")
print("PREDICTIONS")
print("================================================")

print(y_predictions)


# ============================================================
# 19. ACTUAL VS PREDICTED
# ============================================================

result = pd.DataFrame({

    "Actual Price": y_test.values,

    "Predicted Price": y_predictions

})


print("\n================================================")
print("ACTUAL VS PREDICTED")
print("================================================")

print(result)


# ============================================================
# 20. TEST WITH NEW HOUSE
# ============================================================

new_house = pd.DataFrame({

    "area": [7000],

    "bedrooms": [8],

    "bathrooms": [8],

    "age": [1]

})


predicted_price = model.predict(
    new_house
)


print("\n================================================")
print("NEW HOUSE PREDICTION")
print("================================================")

print(new_house)

print(
    "\nPredicted House Price:",
    predicted_price[0]
)


# ============================================================
# 21. SAVE MODEL
# ============================================================

with open(
    "house_price_model.pkl",
    "wb"
) as file:

    pickle.dump(
        model,
        file
    )


print("\n================================================")
print("MODEL SAVED")
print("================================================")

print(
    "house_price_model.pkl created successfully!"
)

print("\nProgram completed successfully!")