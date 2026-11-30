import pandas as pd
laptops = pd.DataFrame({
    "brand": ["Dell", "HP", "Lenovo", "Dell", "HP", "Lenovo", "Asus", "Asus"],
    "ram_gb": [8, 16, 8, 16, 8, 16, 16, 8],
    "price": [95, 140, 85, 150, 90, 135, 120, 80]
})
laptops["brand"] = laptops["brand"].str.strip()
print("Shape:", laptops.shape)
filtered = laptops[(laptops["ram_gb"] >= 16) & (laptops["price"] < 140)]
print(filtered)
average_price = laptops.groupby("brand")["price"].mean()
print(average_price.sort_values(ascending=False))
laptops["price_per_gb"] = (laptops["price"] / laptops["ram_gb"]).round(1)
print(laptops.sort_values("price_per_gb").head(2))
print(laptops[laptops["brand"] == "Dell"])