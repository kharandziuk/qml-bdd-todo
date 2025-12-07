from conan import ConanFile
from conan.tools.cmake import CMakeToolchain, CMakeDeps, cmake_layout


class QmlHelloWorldConan(ConanFile):
    name = "qml-hello-world"
    version = "1.0"
    description = "A simple Qt QML C++ application"
    license = "MIT"
    author = "Your Name"
    topics = ("qt", "qml", "cpp", "desktop")

    settings = "os", "compiler", "build_type", "arch"

    requires = [
        "qt/6.5.3"
    ]

    default_options = {
        "qt/*:shared": True,
        "qt/*:with_vulkan": False,  # Disable Vulkan to avoid warnings
    }

    generators = "CMakeDeps", "CMakeToolchain"

    def layout(self):
        cmake_layout(self)
