import pandas as pd
from sqlalchemy import create_engine

print("=" * 50)
print("DAY 2: DATA CLEANING PIPELINE")
print("=" * 50)

# --- STEP 1: CONNECT TO POSTGRESQL ---
print("\n📡 Connecting to PostgreSQL...")
engine = create_engine('postgresql://postgres:1234@localhost:5432/titanic_db')
print("✅ Connected!")

# --- STEP 2: LOAD RAW DATA ---
print("\n📥 Loading raw data from PostgreSQL...")
df = pd.read_sql('SELECT * FROM titanic_data', engine)
print(f"✅ Loaded {len(df)} rows!")

# --- STEP 3: CHECK MISSING VALUES (BEFORE) ---
print("\n🔍 MISSING VALUES BEFORE CLEANING:")
missing_before = df[['age', 'embarked', 'cabin']].isnull().sum()
print(missing_before)

# --- STEP 4: CLEAN THE DATA ---
print("\n🧹 Cleaning data...")

# 4a: Fill missing Age with average age
average_age = df['age'].mean()
df['age'] = df['age'].fillna(average_age)
print(f"   ✅ Filled missing ages with average: {average_age:.2f}")

# 4b: Fill missing Embarked with 'S' (most common)
df['embarked'] = df['embarked'].fillna('S')
print(f"   ✅ Filled missing embarked with 'S'")

# 4c: Drop Cabin column (77% missing - useless)
df = df.drop(columns=['cabin'])
print(f"   ✅ Dropped 'cabin' column (too many missing values)")

# --- STEP 5: CHECK MISSING VALUES (AFTER) ---
print("\n✅ MISSING VALUES AFTER CLEANING:")
missing_after = df[['age', 'embarked']].isnull().sum()
print(missing_after)

# --- STEP 6: VERIFY CLEANING WORKED ---
print("\n📊 CLEANING SUMMARY:")
print(f"   - Total rows: {len(df)}")
print(f"   - Columns: {len(df.columns)}")
print(f"   - Columns kept: {list(df.columns)}")

# --- STEP 7: SAVE CLEANED DATA TO POSTGRESQL ---
print("\n💾 Loading cleaned data to PostgreSQL...")
df.to_sql('titanic_cleaned', engine, if_exists='replace', index=False)
print("✅ Cleaned data loaded as 'titanic_cleaned'!")

# --- STEP 8: PREVIEW CLEANED DATA ---
print("\n📋 PREVIEW OF CLEANED DATA (first 5 rows):")
print(df[['passengerid', 'name', 'age', 'survived', 'pclass']].head())

print("\n" + "=" * 50)
print("🎉 DAY 2 COMPLETE! Data is clean and loaded!")
print("=" * 50)
