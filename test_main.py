import pytest
import main

def test_CreateAndLoadTable():
    main.ConnectToDatabase(":memory:")
    main.CreateCursor()
    assert main.CreateAndLoadTable("./inventory.csv") == True
    
def test_CreateItem(monkeypatch):
    answers = iter(["iPhone", "Electronics", "100", "1499.00"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    assert main.CreateItem() == True

def test_FindItem(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "Xbox")
    assert main.FindItem() == True

def test_ReadRecords():
    assert main.ReadRecords() == True

def test_UpdateItem(monkeypatch):
    answers = iter(["Laptop", "quantity", "1"])
    monkeypatch.setattr("builtins.input", lambda _: next(answers))
    assert main.UpdateItem() == True

def test_DeleteItem(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "Water Bottle")
    assert main.DeleteItem() == True
    
def test_AnalyzeData():
    assert main.AnalyzeData() == True

@pytest.mark.skip
def test_FindItemSkip(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "Huh")
    assert main.FindItem() == True

@pytest.mark.xfail
def test_DeleteItemFail(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "Winning Lottery Ticket")
    assert main.DeleteItem() == True
    
# python -m pytest 
# Add -v at the end for verbose (tells you what passed and failed)
# Add -s to see the output from the functions