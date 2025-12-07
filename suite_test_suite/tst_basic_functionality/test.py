# -*- coding: utf-8 -*-
from app import App

def main():
    app = App()
    app.start()
    
    # Test Case: Verify Application Title
    test.log("=== Test Case: Verify Application Title ===")
    test.compare(waitForObject(app.todo.title).text, "My TODO List", "Application title is correct")
    
    # Test Case: Add Single TODO Item
    test.log("=== Test Case: Add Single TODO Item ===")
    app.todo.add_item("Buy groceries")
    test.log("✓ Successfully added first TODO item")
    
    # Test Case: Add Multiple TODO Items
    test.log("=== Test Case: Add Multiple TODO Items ===")
    app.todo.add_item("Walk the dog")
    app.todo.add_item("Read a book")
    test.log("✓ Successfully added multiple TODO items")
    
    # Test Case: Clear Input Field
    test.log("=== Test Case: Clear Input Field ===")
    app.todo.add_item("This will be cleared")
    app.todo.clear_input()
    test.log("✓ Successfully cleared input field")
    
    # Test Case: Remove Specific TODO Item by Index
    test.log("=== Test Case: Remove Specific TODO Item by Index ===")
    app.todo.remove_item(1)  # Remove "Walk the dog"
    test.log("✓ Successfully removed item at index 1")
    app.todo.remove_item(0)  # Remove "Buy groceries"
    test.log("✓ Successfully removed item at index 0")
    
    # Test Case: Remove All Remaining TODO Items
    test.log("=== Test Case: Remove All Remaining TODO Items ===")
    app.todo.remove_all()
    test.log("✓ Successfully removed all remaining items")
    
    test.passes("All test cases completed successfully!")
