from src.data_loader import load_dataset, load_reference_codes

df = load_dataset()
codes = load_reference_codes()

print(df.head())
print(df.shape)

print(codes.head())