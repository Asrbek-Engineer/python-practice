import pandas as pd
import csv
import sqlite3
# 1
words = ["sql", "python", "sql", "etl", "sql", "python"]

counter_dict = {}
for w in words:
    counter_dict[w] = counter_dict.get(w, 0) + 1
print(counter_dict)

# 2
nums = [3, 8, 12, 5, 20, 7]

comprehension = [
    i * i
    for i in nums
    if i > 6
]

print(comprehension)

# 3
msgs = """product,quantity
A,5
B,3
A,2
C,7
B,4"""

with open('19_test_prep/sales.csv', 'w', encoding="utf-8") as f:
    f.write(msgs)


data = {}

with open("19_test_prep/sales.csv", "r", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        product = row["product"]
        quantity = int(row["quantity"])
        data[product] = data.get(product, 0) + quantity

print(data)

# 4
df = pd.read_csv("19_test_prep/sales.csv")
conn = sqlite3.connect(":memory:")
df.to_sql("sales", conn, index=False)

result = pd.read_sql_query(
    "select product, sum(quantity) as quantity from sales group by product order by quantity desc limit 2", conn)
print(result)
