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
        print("Issue with database creation: {e}")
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
        print("CSV Load issue: {e}")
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
        print("Issue with file reading to get header: {e}")
        return False
        
    #Create table
    # sql = 'create table if not exists Items (name varchar(100), category varchar(40), quantity int, cost float(0))'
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
    
    
    

    
    

def main():
    '''
    Description:
    '''
    
    ConnectToDatabase("./localDB.db")
    CreateCursor()
    
    #Populate database with remaining records
    #Database CRUD Operations:
    #- All functions must use exception handling and return either True or False based off their success
 
    #- Your main program will implement a menu option for the user to select what CRUD action to perform as well, an Analytics 
    #   option and Quit option
    
    running = True
    while running:
        print("\n---Options---")
        print("1 - Create and populate database")
        print("2 - Create an inventory item")
        print("3 - Find an inventory item")
        print("4 - Display inventory")
        print("5 - Update inventory field")
        print("6 - Delete an inventory item")
        print("7 - Quit")
        option = input("    : ")
        print()
        
        match option:
            #F1 - Create the Database and populate it with a CSV file. The filename must be a parameter passed in.
            case '1':
                CreateAndLoadTable("./inventory.csv")
                
            #F2 - Create an inventory item, where the user will supply all input needed for the item to be created. Anything that is 
            #   entered by the user must use parameterized values to avoid SQL injections
            case '2':
                pass
            
            #F3 - Find an inventory item based off a name, where the user will enter the inventory item name to look up. Anything that 
            #   is entered by the user must use parameterized values to avoid SQL injections
            case '3':
                pass
            
            #F4  - Read all Inventory and display it to the user
            case '4':
                pass
            
            #F5 - Update an inventories field, where the user will enter an inventory item and a new value for the specific field 
            #   to update. Anything that is entered by the user must use parameterized values to avoid SQL injections
            case '5':
                pass
            
            #F6 - Delete an inventory item, where the user will enter an inventory items name to delete. Anything that is entered by 
            #   the user must use parameterized values to avoid SQL injections
            case '6':
                pass
            
            case '7':
                print("Goodbye!")
                running = False
            case _:
                print("Please select one of the options!")
        

if __name__ == "__main__":
    main()

'''
Assignment Outline:
Create a Python program that does the following:
- On startup your main program will load your Inventory CSV file and create a database table based off the header and 
    then populate the database with the remaining records
- The code will then support the standard CRUD operations (below) for your database
- Your program must be documented using PyDoc notation and have created an HTML file
- You must write a test script that will than test the implementation of your CRUD operations
- You will need at least two py documents for your application, one that will be your main code and the second will be your 
    unit tests
- All functions and the your file must be documented using PyDoc. You must have links generated in your document and must 
    supply enough information to understand the purpose and what the function and script is doing.
 
Database CRUD Operations:
- You must create separate functions that will complete the following (there should other functions written to assist your 
    testing and database connection):
- All functions must use exception handling and return either True or False based off their success
  o F1 - Create the Database and populate it with a CSV file. The filename must be a parameter passed in.
  o F2 - Create an inventory item, where the user will supply all input needed for the item to be created. Anything that is 
    entered by the user must use parameterized values to avoid SQL injections
  o F3 - Find an inventory item based off a name, where the user will enter the inventory item name to look up. Anything that 
    is entered by the user must use parameterized values to avoid SQL injections
  o F4 - Read all Inventory and display it to the user
  o F5 - Update an inventories field, where the user will enter an inventory item and a new value for the specific field 
    to update. Anything that is entered by the user must use parameterized values to avoid SQL injections
  o F6 - Delete an inventory item, where the user will enter an inventory items name to delete. Anything that is entered by 
    the user must use parameterized values to avoid SQL injections
 
Main:
- Your main program will implement a menu option for the user to select what CRUD action to perform as well, an Analytics 
    option and Quit option
 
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
