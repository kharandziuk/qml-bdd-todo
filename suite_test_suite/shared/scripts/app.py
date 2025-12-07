# -*- coding: utf-8 -*-
import squish
from todo_page import TodoPage

class App:
    def __init__(self):
        self.todo = TodoPage()

    def start(self):
        squish.startApplication("qml-hello-world")
        squish.test.log("Application started successfully")
