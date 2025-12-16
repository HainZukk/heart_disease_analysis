import pandas as pd

df = pd.read_csv("/Volumes/NO NAME/Data Analytics/Proyect-Title/data/heart.csv")

df.columns = (
    df.columns
        .str.lower()
        .str.replace(" " , "_")
)


# Conversion de datos a binarios (0,1)
df["heart_disease"] = df["heart_disease"].map({
    "Absence" : 0,
    "Presence" : 1
})


# cholesterol_zeros = (df["cholesterol"] == 0).sum()
# bp_zeros = (df["bp"] == 0).sum()
# max_hr_zeros = (df["max_hr"] == 0).sum()


df.to_csv("/Volumes/NO NAME/Data Analytics/Proyect-Title/data/heart_clean.csv", index = False)