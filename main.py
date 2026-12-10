'''
Assignment No. 3
Course: PROG36859
Tyrell St. Kitts
991539017
December 11, 2026
William Barry

Description:
------------
This is assignment 3 which is about creating and navigating a database. As well as using pytest, pydoc and numpy.
'''

import sqlite3
from dataclasses import dataclass, astuple
import csv
import numpy as np
from numpy import random 

#pydoc
#pyhon -m pydoc -w Calcultor
#python -m pydoc -b (starts server to see documentation, 'q' to quit)

@dataclass
class Item:
    name: str
    category: str
    quantity: int
    cost: float
    
    def __post_init__(self):
        if self.quantity < 0:
            raise ValueError("Quantity can't be negative")
        if self.cost < 0:
            raise ValueError("Price can't be negative")


def ConnectToDatabase(database):#"./localDB.db"
    global conn
    try:
        conn = sqlite3.connect(database)
    except Exception as e:
        print(f"Issue with database creation: {e}")
        return False
    else:
        print("Connected to database")
        return True
    
    
def CreateCursor():
    global my_cursor
    my_cursor = conn.cursor()
    return True   
       
       
#Load CSV, about the same assignment 2
def LoadCSV(filepath):
    items = []
    
    try:
        with open(filepath) as file:
            dict_reader = csv.DictReader(file)
            for record in dict_reader:
                items.append(astuple(Item(record["name"], record["category"], int(record["quantity"]), float(record["cost"]))))
    except FileNotFoundError:
        print(f"Error: {filepath} was not found.")
        return False
    except (ValueError, TypeError, KeyError) as e:
        print(f"Error: bad data in {filepath}. {e}")
        return False
    except csv.Error as e:
        print(f"Error with csv: {e}")
        return False
    except Exception as e:
        print(f"CSV Load issue: {e}")
        return False
    else:
        return items 
    
    
#Create table based off header and populate
def CreateAndLoadTable(filepath):
    #Get header
    my_cursor.execute("drop table if exists Items")
    try:
        with open(filepath) as file:
            header = file.readline().rstrip()
    except FileNotFoundError:
        print(f"Error: {filepath} was not found.")
        return False
    except Exception as e:
        print(f"Issue with file reading to get header: {e}")
        return False
        
    #Create table
    sql = f'create table if not exists Items ({header})' #(name , category , quantity , cost)
    try:
        my_cursor.execute(sql)
    except Exception as e:
        print(f"Issue with table creation: {e}")
        return False
    else:
        print("Table created")
    
        #Load csv into list of tuples
        items = LoadCSV(filepath)
        
        #Populate data
        sql = "insert into Items values (?, ?, ?, ?)"
        try:
            my_cursor.executemany(sql, items)
            conn.commit()
        except Exception as e:
            print(f"Issue populating data: {e}")
            return False
        else:
            print("Data populated")
            return True  
    
    
def CreateItem():
    sql = "insert into Items values (?, ?, ?, ?)"
    name = input("Item name: ")
    category = input("Item category: ")
    quantity = int(input("Item quantity: "))
    cost = float(input("Item cost: "))
    try:
        my_cursor.execute(sql, (name, category, quantity, cost,))
        conn.commit()
    except Exception as e:
        print(f"Error creating item: {e}")
        return False
    else:
        print("Item created")
        return True
    

def FindItem():
    name = input("Item name to find: ")
    sql = "select * from Items where name = ?"
    try:
        my_cursor.execute(sql, (name,))
        results = my_cursor.fetchall()
        if not results:
            print(f"No item with name '{name}' in database")
        else:
            for name, category, quantity, cost in results:
                print(f"Name: {name}")
                print(f"Category: {category}")
                print(f"Quantity: {quantity}")
                print(f"Cost: {cost}")
                print("-" * 20)
    except Exception as e:
        print(f"Error finding item: {e}")
        return False
    else:
        return True   
    
    
def ReadRecords():
    sql = "select * from Items"
    try:
        my_cursor.execute(sql)
        results = my_cursor.fetchall()
        if not results:
            print("No items in database")
        else:
            print(f"{'Name':<25}{'Category':<15}{'Qty':>8}{'Cost':>12}")
            print("-" * 60)
            for name, category, quantity, cost in results:
                print(f"{name:<25}{category:<15}{quantity:>8}{cost:>12,.2f}")
    except Exception as e:
        print(f"Error finding item: {e}")
        return False
    else:
        return True


def UpdateItem():
    try:
        name = input("Name of item to change: ")
        my_cursor.execute("select 1 from items where name = ?", (name,))
        if my_cursor.fetchone() is None:
            print(f"No item with name '{name}' in database")
            return False
        cat = input("Name of parameter you want to update (name, category, quantity, cost): ")
        sql = f"Update items set {cat} = ? where name = ?"
        match cat:
            case "name":
                update = input(f"New {cat}: ")
            case "category":
                update = input(f"New {cat}: ")
            case "quantity":
                update = int(input(f"New {cat}: "))
            case "cost":
                update = float(input(f"New {cat}: "))
            case _:
                print("Invalid option")
                return False
            
        my_cursor.execute(sql, (update, name,))
        conn.commit()
    except Exception as e:
        print(f"Issue updating item: {e}")
        return False
    else:
        print("Item updated")
        return True


def DeleteItem():
    try:
        name = input("Name of item to be deleted: ")
        sql = "delete from items where name = ?"
        my_cursor.execute(sql, (name,))
        conn.commit()
    except Exception as e:
        print(f"Issue deleting item: {e}")
        return False
    else:
        print("Item deleted")
        return True


# Analytics
# - Using NumPy extract the data the quantity and cost from your database and calculate the following:
#   o Total Inventory
#   o Average cost of all inventory
#   o Total inventory value (the sum of each inventory items quantity by cost)
def Analyze():
    sql = "select quantity, cost from Items"
    my_cursor.execute(sql)
    np_arr = np.array(my_cursor.fetchall())
    print(np_arr)
    
    total_qty = np.sum(np_arr[:, 0])
    print(f"Total quantity of inventory: {int(total_qty)}")
    
    avg_cost = np.average(np_arr[:, 1])
    print(f"Average cost of all inventory: {avg_cost}")
    
    total_inv = np.sum(np.prod(np_arr, axis=1))
    print(f"{float(total_inv):,.2f}")
    
    
    
def main():
    '''
    Description:
    '''
    
    ConnectToDatabase("./localDB.db")
    CreateCursor()
    CreateAndLoadTable("./inventory.csv")
    
    running = True
    while running:
        print("\n---Options---")
        print("1 - Refresh database (recreate and repopulate)")
        print("2 - Create an inventory item")
        print("3 - Find an inventory item")
        print("4 - Display inventory")
        print("5 - Update inventory field")
        print("6 - Delete an inventory item")
        print("7 - Analytics")
        print("8 - Quit")
        option = input("    : ")
        print()
        
        match option:
            #F1 - Create the Database and populate it with a CSV file. The filename must be a parameter passed in.
            case '1':
                CreateAndLoadTable("./inventory.csv")
                
            #F2 - Create an inventory item, where the user will supply all input needed for the item to be created. Anything that is 
            #   entered by the user must use parameterized values to avoid SQL injections
            case '2':
                CreateItem()
            
            #F3 - Find an inventory item based off a name, where the user will enter the inventory item name to look up. Anything that 
            #   is entered by the user must use parameterized values to avoid SQL injections
            case '3':
                FindItem()
            
            #F4  - Read all Inventory and display it to the user
            case '4':
                ReadRecords()
            
            #F5 - Update an inventories field, where the user will enter an inventory item and a new value for the specific field 
            #   to update. Anything that is entered by the user must use parameterized values to avoid SQL injections
            case '5':
                UpdateItem()
            
            #F6 - Delete an inventory item, where the user will enter an inventory items name to delete. Anything that is entered by 
            #   the user must use parameterized values to avoid SQL injections
            case '6':
                DeleteItem()
            #Analytics
            case '7':
                Analyze()
            case '8':
                print("Goodbye!")
                running = False
            case _:
                print("Please select one of the options!")
        

if __name__ == "__main__":
    main()

'''
Assignment Outline:
Create a Python program that does the following:
- Your program must be documented using PyDoc notation and have created an HTML file
- You must write a test script that will than test the implementation of your CRUD operations
- You will need at least two py documents for your application, one that will be your main code and the second will be your 
    unit tests
- All functions and the your file must be documented using PyDoc. You must have links generated in your document and must 
    supply enough information to understand the purpose and what the function and script is doing.

 
Analytics
- Using NumPy extract the data the quantity and cost from your database and calculate the following:
  o Total Inventory
  o Average cost of all inventory
  o Total inventory value (the sum of each inventory items quantity by cost)

 
Unit Testing
- You need to write a secondary script that will conduct unit testing on the following functions in your main program:
  o Create the Database table and populate it with a CSV file.
  o Create an inventory item.
  o Find an inventory item based off a name.
  o Read all Inventory and display it to the user.
  o Update an inventories field.
  o Delete an inventory item.
  o Analytics
- You must also create two more tests with the following requirements (these can be similar tests from above):
  o One must be ignored
  o Another must supply different information that fails yet passes (because the intent was to fail)
 
 
Rubric
Evaluation Breakdown
Database
  Connection and Setup          5.00 / 5.00
  Create Table                 10.00 / 10.00
  Create Inventory Item         7.50 / 7.50
  Read All Inventory Items      5.00 / 5.00
  Find Inventory Item           5.00 / 5.00
  Update Inventory Item Qty     7.50 / 7.50
  Delete Inventory Item         5.00 / 5.00
  Analytic                      5.00 / 5.00
Testing
  Create Table                  5.00 / 5.00
  Create Inventory Item         7.50 / 7.50
  Read All Inventory Items      5.00 / 5.00
  Find Inventory Item           5.00 / 5.00
  Update Inventory Item Qty     7.50 / 7.50
  Delete Inventory Item         5.00 / 5.00
  Analytic                      5.00 / 5.00
  Skip Test                     5.00 / 5.00
  Fail but success Test         5.00 / 5.00
Total Evaluation              100.00 / 100.00
'''
