import pandas as pd

df = pd.read_parquet("data/raw/nyc_311_raw.parquet")

print("DataSet shape: ", df.shape)

missing = df.isnull().sum()

missing_percentage = (df.isnull().mean() * 100).round(2)

# Create missing-value report

report = pd.DataFrame({
    "Missing_Count": missing,
    "Missing_Percentage": missing_percentage
})

report = report.sort_values(
    by = "Missing_Percentage", ascending=False
)

print("Missing value report: ")
print(report.to_string())

#Check some important columns

print("\nComplaint Types:")
print(df["complaint_type"].value_counts().head(10))

