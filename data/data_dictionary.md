
# Data Dictionary File

Create:

```
data/data_dictionary.md
```

Paste:

---

# 📊 Data Dictionary — House Price Dataset

This dataset contains residential property characteristics used to predict market price.

| Column        | Type        | Description                  | Example    |
| ------------- | ----------- | ---------------------------- | ---------- |
| Property_ID   | Categorical | Unique property identifier   | P123       |
| Area          | Numeric     | Property size in square feet | 1200       |
| Bedrooms      | Numeric     | Number of bedrooms           | 3          |
| Bathrooms     | Numeric     | Number of bathrooms          | 2          |
| Age           | Numeric     | Property age in years        | 5          |
| Location      | Categorical | Geographic category          | CityCenter |
| Property_Type | Categorical | Property classification      | Apartment  |
| Price         | Numeric     | Market sale price            | 12,450,000 |

---

## Target Variable

**Price**

Continuous variable representing property value.

---

## Feature Types

Numeric features:

* Area
* Bedrooms
* Bathrooms
* Age

Categorical features:

* Location
* Property_Type



