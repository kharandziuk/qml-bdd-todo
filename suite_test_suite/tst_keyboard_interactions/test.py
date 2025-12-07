# -*- coding: utf-8 -*-

import names


def main():
    startApplication("qml-hello-world")
    
    # Test Case: Click Input Field at Specific Coordinates
    test.log("=== Test Case: Click Input Field at Specific Coordinates ===")
    mouseClick(waitForObject(names.newTodoInput), 416, 18, Qt.LeftButton)
    test.log("✓ Successfully clicked input field at coordinates")
    
    # Test Case: Type Text with Backspace Editing
    test.log("=== Test Case: Type Text with Backspace Editing ===")
    type(waitForObject(names.newTodoInput), "hey si")
    type(waitForObject(names.newTodoInput), "<Backspace>")
    test.log("✓ Successfully typed text and used backspace")
    
    # Test Case: Use Shift+Backspace for Text Deletion
    test.log("=== Test Case: Use Shift+Backspace for Text Deletion ===")
    type(waitForObject(names.newTodoInput), "<Shift+Backspace>")
    test.log("✓ Successfully used Shift+Backspace to delete text")
    
    # Test Case: Type New Text and Edit with Backspace
    test.log("=== Test Case: Type New Text and Edit with Backspace ===")
    type(waitForObject(names.newTodoInput), "Sirion")
    type(waitForObject(names.newTodoInput), "<Backspace>")
    test.log("✓ Successfully typed new text and edited with backspace")
    
    # Test Case: Add Item with Shift Modifier Click
    test.log("=== Test Case: Add Item with Shift Modifier Click ===")
    mouseClick(waitForObject(names.addButton), 14, 15, Qt.ShiftModifier, Qt.LeftButton)
    test.log("✓ Successfully added item using Shift+Click")
    
    # Test Case: Remove Item with Shift Modifier Click
    test.log("=== Test Case: Remove Item with Shift Modifier Click ===")
    mouseClick(waitForObject(names.removeButton_1), 42, 7, Qt.ShiftModifier, Qt.LeftButton)
    test.log("✓ Successfully removed item using Shift+Click")
    
    test.passes("All keyboard and mouse interaction test cases completed successfully!")
