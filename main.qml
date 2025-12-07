import QtQuick
import QtQuick.Window
import QtQuick.Controls
import QtQuick.Controls.Basic
import QtQuick.Layouts

Window {
    width: 640
    height: 480
    visible: true
    title: qsTr("TODO App")
    color: "#e8f5e8"  // Light green background

    ColumnLayout {
        anchors.fill: parent
        anchors.margins: 20
        spacing: 20

        Text {
            objectName: "titleText"
            text: "My TODO List"
            font.pixelSize: 28
            font.bold: true
            color: "#2e7d32"  // Dark green title
            Layout.alignment: Qt.AlignHCenter
        }

        // Add new item form - moved to top
        Rectangle {
            Layout.fillWidth: true
            height: 50
            color: "#c8e6c9"  // Light green background for form
            radius: 8
            border.color: "#4caf50"
            border.width: 1

            RowLayout {
                anchors.fill: parent
                anchors.margins: 10
                spacing: 10

                TextField {
                    id: newTodoInput
                    objectName: "newTodoInput"
                    placeholderText: "Enter new TODO item..."
                    Layout.fillWidth: true
                    background: Rectangle {
                        color: "white"
                        radius: 4
                        border.color: "#66bb6a"
                        border.width: 1
                    }
                }

                Button {
                    objectName: "addButton"
                    text: "Add"
                    background: Rectangle {
                        color: parent.pressed ? "#388e3c" : "#4caf50"  // Darker green when pressed
                        radius: 4
                    }
                    contentItem: Text {
                        text: parent.text
                        color: "white"
                        font.bold: true
                        horizontalAlignment: Text.AlignHCenter
                        verticalAlignment: Text.AlignVCenter
                    }
                    onClicked: {
                        todoModel.addTodo(newTodoInput.text)
                        newTodoInput.text = ""
                    }
                }
            }
        }

        // TODO List
        Rectangle {
            Layout.fillWidth: true
            Layout.fillHeight: true
            color: "#f1f8e9"  // Very light green background
            radius: 8
            border.color: "#4caf50"
            border.width: 1

            ListView {
                id: todoList
                objectName: "todoList"
                anchors.fill: parent
                anchors.margins: 10
                spacing: 8
                model: todoModel.todos

                delegate: Rectangle {
                    width: parent.width
                    height: 50
                    color: "white"
                    radius: 6
                    border.color: "#81c784"
                    border.width: 1

                    RowLayout {
                        anchors.fill: parent
                        anchors.margins: 10
                        spacing: 10

                        Text {
                            text: modelData
                            font.pixelSize: 16
                            color: "#2e7d32"
                            Layout.fillWidth: true
                        }

                        Button {
                            objectName: "removeButton_" + index
                            text: "Remove"
                            background: Rectangle {
                                color: parent.pressed ? "#d32f2f" : "#f44336"  // Darker red when pressed
                                radius: 4
                            }
                            contentItem: Text {
                                text: parent.text
                                color: "white"
                                font.bold: true
                                horizontalAlignment: Text.AlignHCenter
                                verticalAlignment: Text.AlignVCenter
                            }
                            onClicked: {
                                todoModel.removeTodo(index)
                            }
                        }
                    }
                }
            }
        }
    }
}
