# -*- coding: utf-8 -*-
import squish
import names

class TodoPage:
    def __init__(self):
        # Locators from your names.py
        self.title = names.titleText
        self.input_field = names.newTodoInput
        self.add_button = names.addButton

    def add_item(self, text):
        obj = squish.waitForObject(self.input_field)
        squish.type(obj, text)
        squish.mouseClick(squish.waitForObject(self.add_button))

    def remove_item(self, index):
        # Dynamically accessing the indexed buttons from your names.py
        btn_name = getattr(names, f"removeButton_{index}")
        squish.mouseClick(squish.waitForObject(btn_name))

    def clear_input(self):
        obj = squish.waitForObject(self.input_field)
        obj.text = ""

    def remove_all(self):
        while squish.object.exists(names.removeButton_0):
            squish.mouseClick(squish.waitForObject(names.removeButton_0))
