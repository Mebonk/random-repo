import sqlite3 # Load the sqlite3 module so we can use its functions.

conn = sqlite3.connect("foods.db") 
# Connect to the database file "foods.db". If it doesn't exist, it will be created. "Open a connection to foods.db"
cursor = conn.cursor()
# From this connection, give me a tool to run SQL commands

cursor.execute(
    "CREATE TABLE IF NOT EXISTS foods (name TEXT, price REAL)" # REAL allows decimals INTEGER only allows whole numbers
)

while True:
    food = input("enter a food to buy (q to quit):")
    if food.lower() == "q":
        break
    price = float(input(f"enter the price of a {food}: $")) # no else since if we break, the rest of the code won't run
    cursor.execute(
    "INSERT INTO foods VALUES (?, ?)", 
    (food, price)
    ) # INSERT INTO foods VALUES (food, price)
 # Using placeholders like ?, ? tells SQLite: "These are just data values, not SQL commands."
conn.commit() # Save the changes to the database file.

print("\n----- YOUR CART -----")

cursor.execute("SELECT * FROM foods")

total = 0

for food, price in cursor.fetchall():
    print(f"{food} - ${price}")
    total += price

print()
print(f"total: ${total}")

conn.close()