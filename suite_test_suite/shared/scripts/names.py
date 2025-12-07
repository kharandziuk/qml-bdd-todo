# encoding: UTF-8

from objectmaphelper import *

# Main window
todoAppWindow = {"title": "TODO App", "type": "QQuickWindowQmlImpl", "visible": True}

# UI Elements
titleText = {"container": todoAppWindow, "objectName": "titleText", "type": "Text", "visible": True}
newTodoInput = {"container": todoAppWindow, "objectName": "newTodoInput", "type": "TextField", "visible": True}
addButton = {"container": todoAppWindow, "objectName": "addButton", "type": "Button", "visible": True}
todoList = {"container": todoAppWindow, "objectName": "todoList", "type": "ListView", "visible": True}

# Remove buttons (indexed by position)
removeButton_0 = {"container": todoAppWindow, "objectName": "removeButton_0", "type": "Button", "visible": True}
removeButton_1 = {"container": todoAppWindow, "objectName": "removeButton_1", "type": "Button", "visible": True}
removeButton_2 = {"container": todoAppWindow, "objectName": "removeButton_2", "type": "Button", "visible": True}
removeButton_3 = {"container": todoAppWindow, "objectName": "removeButton_3", "type": "Button", "visible": True}
removeButton_4 = {"container": todoAppWindow, "objectName": "removeButton_4", "type": "Button", "visible": True}
