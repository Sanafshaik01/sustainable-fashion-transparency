import pandas as pd

df = pd.read_csv(r"C:\Users\Sana Shaik\Downloads\Sus_Fashion\Wikitrate_Fashion.csv", skiprows = 4) # ignore the first 4 lines (not necessary)

# pivot so each brand is a row and each metric is a column <- easier to read (turning list into a spreadsheet)
df_pivot = df.pivot_table(
    index = 'Company', # becomes row
    columns = 'Metric', # becomes column
    values = 'Value', # fill the table with yes or no values cuz metrics are more like questions
    aggfunc = 'first', # if there are duplicates, just take first value
)

print(df_pivot.shape) # rows and columns
print(df_pivot.columns.tolist()) # gives us list of column names

# Clean up column names by removing the "Fashion Revolution+" prefix so easy to read
df_pivot.columns = [col.replace('Fashion Revolution+', '') for col in df_pivot.columns]

# Goes through every column for each brand and counts how many cells say "Yes". Stores that number in a new column called "Yes_Count"
# axis = 1 = going across and axis = 0 = going down. we want a score per brand NOT per metric
df_pivot['Yes_Count'] = (df_pivot == 'Yes').sum(axis=1)
# Same thing but counts "No" answers
df_pivot['No_Count'] = (df_pivot == 'No').sum(axis=1)
# Divides Yes answers by 79 (total metrics) and multiplies by 100 to get a percentage.
df_pivot['Score_Pct'] = (df_pivot['Yes_Count'] / 79 * 100).round(1)

# Show the scoreboard: Pulls only those 3 columns and sorts brands from highest to lowest score. ascending=False means highest first.
scoreboard = df_pivot[['Yes_Count', 'No_Count', 'Score_Pct']].sort_values('Score_Pct', ascending=False)
print("=== BRAND TRANSPARENCY SCOREBOARD ===")
print(scoreboard)

# Which metrics are brands most commonly hiding?
# iloc = lets you select specific rows and columns from your data table by using their exact numerical row and column positions (like coordinates) starting from 0
# [:,:-3] <- means all rows (all 7 brands) and all columns except the last 3 (cuz those we made them and are not real metrics)
# and then converts every cell to true or false.
# we use axis = 0 (going down) so each metric how many brands said yes or no. WE WANT A SCORE PER METRIC INSTEAD OF SCORE PER BRAND
metric_scores = (df_pivot.iloc[:, :-3] == 'Yes').sum(axis=0).sort_values(ascending=False)

print("=== TOP 10 METRICS BRANDS ARE MOST TRANSPARENT ABOUT ===")
print(metric_scores.head(10))

print("\n=== TOP 10 METRICS BRANDS ARE LEAST TRANSPARENT ABOUT ===")
print(metric_scores.tail(10))

print("\n=== METRICS WHERE NOBODY SAID YES ===")
print(metric_scores[metric_scores == 0])

# Head to head comparison on critical climate metrics, that we hand picked (climate accountability and worker pay)
climate_metrics = [
    'Decarbonisation Commitment',
    'Decarbonisation Progress',
    'Science Based Targets',
    'Discloses Carbon Emissions',
    'Scope 3 Emissions Breakdown',
    'Fossil Fuel Phase-Out Target',
    'Renewable Energy Target (Supply Chain)',
    'Executive Pay Linked to Carbon Reduction',
    'Supplier Incentives to Improve Environmental Impacts',
    'Discloses Progress toward the payment of a Living Wage to workers in the supply chain'
]

climate_comparison = df_pivot[climate_metrics]

print("=== CLIMATE ACCOUNTABILITY: HEAD TO HEAD ===")
print(climate_comparison.to_string()) # forces python to print the entire table without cutting anything off

# Save the pivoted data to CSV for SQL use
df_pivot.to_csv(r"C:\Users\Sana Shaik\Downloads\Sus_Fashion\fashion_pivot.csv")
print("Saved successfully!")

# set up sqlite
import sqlite3
import pandas as pd

# forces pandas to show all columns without abbreviating anything
pd.set_option('display.max_columns', None)
pd.set_option('display.width', None)

# Load the pivoted CSV
df = pd.read_csv(r"C:\Users\Sana Shaik\Downloads\Sus_Fashion\fashion_pivot.csv")

# Clean column names for SQL (remove spaces and special characters)
# [^a-zA-Z0-9_]', '_' <- no space and looks for any character that is NOT a letter, a number or underscore. "^" <- means not.
# This tells pandas to interpret those brackets and symbols as a regular expression pattern rather than looking for those exact literal characters.
df.columns = df.columns.str.replace(r'[^a-zA-Z0-9_]', '_', regex=True)

# Create SQLite database and load data
# Creates a connection to a lightweight, file-based SQL database
conn = sqlite3.connect(r"C:\Users\Sana Shaik\Downloads\Sus_Fashion\fashion.db")
# "df.to_sql" = actually exports your pandas data table into that database. 'fashion_brands' is the name of the new table inside the database where our data lives
# "conn" passes the connection we made so padas knows which database file to write to. 
# if_ exists --> saftey setting so if name already exists to replace it with our fresh data and prevent duplicate errors
# index = false --> makes sure that only our actual, meaningful data gets saved into SQL
df.to_sql('fashion_brands', conn, if_exists='replace', index=False)

print("Database created successfully!")
print("Columns loaded:", df.columns.tolist())

# SQL STARTS
# Everything between the opening """ and closing """ is treated as one string, even across multiple lines. underscores are more sql friendly as it does not accept spaces
# Query 1: Brand transparency scoreboard
q1 = """
SELECT Company, Yes_Count, No_Count, Score_Pct
FROM fashion_brands
ORDER BY Score_Pct DESC
"""

# Query 2: Which brands have Science Based Targets? orders by alphabetical company name
q2 = """
SELECT Company, Science_Based_Targets, Decarbonisation_Commitment, Decarbonisation_Progress
FROM fashion_brands
ORDER BY Company
"""

# Query 3: Living wage and worker accountability
q3 = """
SELECT Company, 
       Discloses_Approach_to_Living_Wage,
       Discloses_Strategy_to_Achieving_Living_Wage,
       Discloses_Progress_toward_the_payment_of_a_Living_Wage_to_workers_in_the_supply_chain,
       Publishes_Percentage_or_Number_of_Workers_Earning_a_Living_Wage
FROM fashion_brands
ORDER BY Company
"""
# Query 4: Above vs below average transparency (auto-calculated)
q4 = """
SELECT Company, Score_Pct,
       CASE WHEN Score_Pct >= (SELECT AVG(Score_Pct) FROM fashion_brands) 
            THEN 'Above Average'
            ELSE 'Below Average'
       END AS Transparency_Level
FROM fashion_brands
ORDER BY Score_Pct DESC
"""

print("=== Q1: TRANSPARENCY SCOREBOARD ===")
print(pd.read_sql_query(q1, conn))

print("\n=== Q2: SCIENCE BASED TARGETS & DECARBONISATION ===")
print(pd.read_sql_query(q2, conn))

print("\n=== Q3: LIVING WAGE ACCOUNTABILITY ===")
print(pd.read_sql_query(q3, conn))

print("\n=== Q4: ABOVE VS BELOW AVERAGE TRANSPARENCY ===")
print(pd.read_sql_query(q4, conn))

# Save all query results to CSV for Power BI
pd.read_sql_query(q1, conn).to_csv(r"C:\Users\Sana Shaik\Downloads\Sus_Fashion\scoreboard.csv", index=False)
pd.read_sql_query(q2, conn).to_csv(r"C:\Users\Sana Shaik\Downloads\Sus_Fashion\decarbonisation.csv", index=False)
pd.read_sql_query(q3, conn).to_csv(r"C:\Users\Sana Shaik\Downloads\Sus_Fashion\living_wage.csv", index=False)
pd.read_sql_query(q4, conn).to_csv(r"C:\Users\Sana Shaik\Downloads\Sus_Fashion\transparency_level.csv", index=False)

print("All files saved successfully!")
