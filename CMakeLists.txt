cmake_minimum_required(VERSION 3.16)

project(qml-hello-world LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

find_package(Qt6 REQUIRED COMPONENTS Core Quick)

qt_standard_project_setup()

qt_add_executable(qml-hello-world
    main.cpp
)

qt_add_qml_module(qml-hello-world
    URI HelloWorld
    VERSION 1.0
    QML_FILES main.qml
)

target_link_libraries(qml-hello-world PRIVATE Qt6::Core Qt6::Quick)
