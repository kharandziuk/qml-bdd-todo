cmake_minimum_required(VERSION 3.16)

# Include Conan toolchain if available (when using Conan)
if(EXISTS "${CMAKE_BINARY_DIR}/conan_toolchain.cmake")
    include("${CMAKE_BINARY_DIR}/conan_toolchain.cmake")
endif()

project(qml-hello-world LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

# Suppress Vulkan header warnings (Qt will fall back to other rendering backends)
set(CMAKE_DISABLE_FIND_PACKAGE_WrapVulkanHeaders TRUE)

# Export compile commands for clang-tidy
set(CMAKE_EXPORT_COMPILE_COMMANDS ON)

# Enable Clang-Tidy for static analysis
find_program(CLANG_TIDY_EXE NAMES clang-tidy
    PATHS /opt/homebrew/bin /opt/homebrew/Cellar/llvm/21.1.7/bin
    NO_DEFAULT_PATH)
if(NOT CLANG_TIDY_EXE)
    find_program(CLANG_TIDY_EXE NAMES clang-tidy)  # Fallback to system PATH
endif()
if(CLANG_TIDY_EXE)
    set(CMAKE_CXX_CLANG_TIDY "${CLANG_TIDY_EXE}")
    message(STATUS "Clang-Tidy found: ${CLANG_TIDY_EXE}")
endif()

# Enable Clazy for Qt-specific static analysis
find_program(CLAZY_EXE NAMES clazy
    PATHS /opt/homebrew/bin /opt/homebrew/Cellar/clazy/1.15_1/bin
    NO_DEFAULT_PATH)
if(NOT CLAZY_EXE)
    find_program(CLAZY_EXE NAMES clazy)  # Fallback to system PATH
endif()
if(CLAZY_EXE)
    set(CMAKE_CXX_CLAZY "${CLAZY_EXE}")
    message(STATUS "Clazy found: ${CLAZY_EXE}")
endif()

# Find Qt6 - Conan will provide it if using Conan, otherwise fallback to system
find_package(Qt6 REQUIRED COMPONENTS Core Quick)

# Set Qt policies
qt_policy(SET QTP0001 NEW)

qt_standard_project_setup()

qt_add_executable(qml-hello-world
    MACOSX_BUNDLE
    main.cpp
    todomodel.cpp
    todomodel.h
)

qt_add_qml_module(qml-hello-world
    URI HelloWorld
    VERSION 1.0
    QML_FILES main.qml
)

target_link_libraries(qml-hello-world PRIVATE Qt6::Core Qt6::Quick)

# Configure macOS app bundle properties
if(APPLE)
    set_target_properties(qml-hello-world PROPERTIES
        MACOSX_BUNDLE TRUE
        MACOSX_BUNDLE_GUI_IDENTIFIER com.example.qml-hello-world
        MACOSX_BUNDLE_BUNDLE_NAME "QML Todo"
        MACOSX_BUNDLE_BUNDLE_VERSION "1.0.0"
        MACOSX_BUNDLE_SHORT_VERSION_STRING "1.0"
        MACOSX_BUNDLE_INFO_STRING "QML Todo Application"
        XCODE_ATTRIBUTE_CODE_SIGN_IDENTITY "-"
        XCODE_ATTRIBUTE_CODE_SIGN_ENTITLEMENTS ""
        XCODE_ATTRIBUTE_ENABLE_HARDENED_RUNTIME "YES"
    )
    
    # Install the app bundle
    install(TARGETS qml-hello-world
        BUNDLE DESTINATION .
        RUNTIME DESTINATION ${CMAKE_INSTALL_BINDIR}
    )
    
    # Deploy Qt dependencies into the app bundle
    qt_generate_deploy_qml_app_script(
        TARGET qml-hello-world
        OUTPUT_SCRIPT deploy_script
        NO_UNSUPPORTED_PLATFORM_ERROR
    )
    install(SCRIPT ${deploy_script})
    
    # Ad-hoc code signing for development (fixes "Code Signature Invalid" errors)
    add_custom_command(TARGET qml-hello-world POST_BUILD
        COMMAND codesign --force --deep --sign - "$<TARGET_BUNDLE_DIR:qml-hello-world>"
        COMMENT "Ad-hoc signing the app bundle for development"
        VERBATIM
    )
endif()

# Custom targets for static analysis
if(CLANG_TIDY_EXE)
    add_custom_target(clang-tidy
        COMMAND ${CLANG_TIDY_EXE} -p ${CMAKE_BINARY_DIR} --header-filter=${CMAKE_SOURCE_DIR}/.* ${CMAKE_SOURCE_DIR}/*.cpp ${CMAKE_SOURCE_DIR}/*.h
        WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
        COMMENT "Running Clang-Tidy on source files"
    )
endif()

if(CLAZY_EXE)
    add_custom_target(clazy
        COMMAND ${CLAZY_EXE} -p ${CMAKE_BINARY_DIR} ${CMAKE_SOURCE_DIR}/*.cpp ${CMAKE_SOURCE_DIR}/*.h
        WORKING_DIRECTORY ${CMAKE_SOURCE_DIR}
        COMMENT "Running Clazy on source files"
    )
endif()

if(CLANG_TIDY_EXE AND CLAZY_EXE)
    add_custom_target(analyze
        COMMAND ${CMAKE_COMMAND} --build ${CMAKE_BINARY_DIR} --target clang-tidy
        COMMAND ${CMAKE_COMMAND} --build ${CMAKE_BINARY_DIR} --target clazy
        COMMENT "Running both Clang-Tidy and Clazy analysis"
    )
endif()
