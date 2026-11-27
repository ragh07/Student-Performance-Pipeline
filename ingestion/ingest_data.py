
import pandas as pd

# Step 1: Read Mathematics dataset
math = pd.read_csv("data/raw/student-mat.csv", sep=";")

# Step 2: Read Portuguese dataset
portuguese = pd.read_csv("data/raw/student-por.csv", sep=";")

# Step 3: Display dataset dimensions
print("Mathematics Dataset:", math.shape)
print("Portuguese Dataset:", portuguese.shape)

# Step 4: Display first five rows
print("\nMathematics Data:")
print(math.head())

print("\nPortuguese Data:")
print(portuguese.head())
