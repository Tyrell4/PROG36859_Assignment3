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

    
Methods:
    ConnectToDatabase(database):
        Create a connection and connect to provided database
    CreateCursor():
        Create a cursor for sql execution database traversal   
    LoadCSV(filepath):
        Load the data from a given csv file into a list of Items and return that list
    CreateAndLoadTable(filepath):
        Create table using header from csv file. Populate table with csv data
    CreateItem():
        Create and insert a user provided item into the table
    FindItem():
        Find a user specified item in the table
    ReadRecords():
        Display all items from the table
    UpdateItem():
        Check if a user specified item is in the table and then update a user specified parameter
    DeleteItem():
        Delete a user provided item from the table
    AnalyzeData():
        Extract the quantity and cost data from your database and use Numpy to calculate total quantity of inventory, average cost of inventory and total cost of all inventory
        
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
    '''
    Description:
    ------------
    This is a dataclass for Items to go into the Database.
    '''
    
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
    """
    Name:
        ConnectToDatabase
    
    Description:
        Create a connection and connect to provided database   
    
    Parameters:
        database (path string) - file path for creation of local database
    
    Returns:
        bool: True if successful or false if unsuccessful
    """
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
    """
    Name:
        CreateCursor
    
    Description:
        Create a cursor for sql execution database traversal   
    
    Returns:
        bool: True
    """
    global my_cursor
    try:
        my_cursor = conn.cursor()
    except Exception as e:
        print(e)
        return False
    return True   
       
       
def LoadCSV(filepath):
    """
    Name:
        LoadCSV
    
    Description:
        Load the data from a given csv file into a list of Items and return that list   
    
    Parameters:
        filepath (file) - csv file holding inventory data
    
    Returns:
        List of Items if successful or false if unsuccessful
    """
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
    
    
def CreateAndLoadTable(filepath):
    """
    Name:
        CreateAndLoadTable
    
    Description:
        Create table using header from csv file. Populate table with csv data
    
    Parameters:
        filepath (file) - csv file holding inventory data
    
    Returns:
        bool: True if successful and false if unsuccessful
    """
    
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
        if items is False:
            return False
        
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
    """
    Name:
        CreateItem
    
    Description:
        Create and insert a user provided item into the table
    
    Returns:
        bool: True if successful or false if unsuccessful
    """
    sql = "insert into Items values (?, ?, ?, ?)"
    name = input("Item name: ")
    category = input("Item category: ")
    try:
        quantity = int(input("Item quantity: "))
        cost = float(input("Item cost: "))
    except ValueError:
        print("Incorrect value input")
        return False
    except Exception as e:
        print(f"Error creating item: {e}")
    try:
        item = Item(name, category, quantity, cost)
    except ValueError:
        return False
    try:
        my_cursor.execute(sql, (item.name, item.category, item.quantity, item.cost,))
        conn.commit()
    except Exception as e:
        print(f"Error creating item: {e}")
        return False
    else:
        print("Item created")
        return True
    

def FindItem():
    """
    Name:
        FindItem
    
    Description:
        Find a user specified item in the table
    
    Returns:
        bool: True if successful or false if unsuccessful
    """
    name = input("Item name to find: ")
    sql = "select * from Items where name = ?"
    try:
        my_cursor.execute(sql, (name,))
        results = my_cursor.fetchall()
        if not results:
            print(f"No item with name '{name}' in database")
            return False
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
    """
    Name:
        ReadRecords
    
    Description:
        Display all items from the table
    
    Returns:
        bool: True if successful or false if unsuccessful
    """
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
    """
    Name:
        UpdateItem
    
    Description:
        Check if a user specified item is in the table and then update a user specified parameter
    
    Returns:
        bool: True if successful or false if unsuccessful
    """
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
    """
    Name:
        DeleteItem
    
    Description:
        Delete a user provided item from the table
    
    Returns:
        bool: True if successful or false if unsuccessful
    """
    try:
        name = input("Name of item to be deleted: ")
        sql = "delete from items where name = ?"
        my_cursor.execute(sql, (name,))
        conn.commit()
        if my_cursor.rowcount == 0:
            print(f"{name} not in database.")
            return False
    except Exception as e:
        print(f"Issue deleting item: {e}")
        return False
    else:
        print("Item deleted")
        return True


def AnalyzeData():
    """
    Name:
        AnalyzeData
    
    Description:
        Extract the quantity and cost data from your database and use Numpy to calculate total quantity of inventory, average cost of inventory and total cost of all inventory
    
    Returns:
        bool: True if successful and false if unsuccessful
    """
    sql = "select quantity, cost from Items"
    try:
        my_cursor.execute(sql)
        results = my_cursor.fetchall()
        
        if not results:
            print("Cannot analyze")
            return False
            
        np_arr = np.array(results)
        
        total_qty = np.sum(np_arr[:, 0])
        print(f"Total quantity of inventory: {int(total_qty)}")
        
        avg_cost = np.average(np_arr[:, 1])
        print(f"Average cost of all inventory: {float(avg_cost):,.2f}")
        
        total_inv = np.sum(np.prod(np_arr, axis=1))
        print(f"Total cost of all inventory: {float(total_inv):,.2f}")
        
    except Exception as e:
        print(f"Issue with numpy operations: {e}")
        return False
    else:
        return True
    
    
    
def main():
    '''
    Name:
        main
        
    Description:
        This function contains all the code for running the program as well as a menu for crud operations
    '''
    
    if not ConnectToDatabase("./localDB.db") or not CreateCursor():
        return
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
            case '1':
                CreateAndLoadTable("./inventory.csv")
            case '2':
                CreateItem()
            case '3':
                FindItem()
            case '4':
                ReadRecords()
            case '5':
                UpdateItem()
            case '6':
                DeleteItem()
            #Analytics
            case '7':
                AnalyzeData()
            case '8':
                print("Goodbye!")
                conn.close()
                running = False
            case _:
                print("Please select one of the options!")
        

if __name__ == "__main__":
    main()

'''
Assignment Outline:
Create a Python program that does the following:
- You must write a test script that will than test the implementation of your CRUD operations

 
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
