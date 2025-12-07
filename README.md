# QML Hello World

A simple Qt QML C++ application that displays a "Hello World" message in a window.

## Dependencies

This project uses Conan 2 to manage all dependencies, including Qt6, CMake, and the C++ toolchain.

### Conan 2
Conan 2 is a C++ package manager that manages Qt6 and all other dependencies automatically.

#### Installation
```bash
# Using pip (recommended)
pip install conan

# Or using Homebrew (macOS)
brew install conan

# Verify installation
conan --version
```

#### Conan Remote Configuration
After installing Conan, add the necessary remotes:
```bash
conan remote add conancenter https://center.conan.io
```

## Building and Running

1. Clone or download this project
2. Install and configure Conan 2 (see Dependencies section above)
3. Run the setup script:
   ```bash
   ./setup_conan.sh
   ```

4. Build the project:
   ```bash
   cd build
   make
   ```
   Or on Windows with Visual Studio:
   ```bash
   cmake --build .
   ```

5. Run the application:
   ```bash
   ./qml-hello-world
   ```
   Or on Windows:
   ```bash
   qml-hello-world.exe
   ```

## Static Analysis

This project includes support for Clang-Tidy and Clazy static analysis tools to help maintain code quality and catch potential issues.

### Prerequisites

#### Clang-Tidy
Clang-Tidy is a clang-based C++ "linter" tool.

**Installation on macOS:**
```bash
brew install llvm
```

**Installation on Ubuntu/Debian:**
```bash
sudo apt install clang-tidy
```

#### Clazy
Clazy is a Qt-oriented static analyzer.

**Installation on macOS:**
```bash
brew install clazy
```

**Installation on Ubuntu/Debian:**
```bash
sudo apt install clazy
```

### Running Analysis

After installing the tools and building the project, you can run static analysis:

1. **Clang-Tidy only:**
   ```bash
   cd build
   make clang-tidy
   ```

2. **Clazy only:**
   ```bash
   cd build
   make clazy
   ```

3. **Both tools:**
   ```bash
   cd build
   make analyze
   ```

### Configuration Files

- `.clang-tidy` - Configuration for Clang-Tidy with Qt-appropriate checks enabled
- `.clazy` - Configuration for Clazy with Qt6-specific analysis enabled

## Project Structure

- `CMakeLists.txt` - CMake build configuration
- `conanfile.py` - Conan 2 package configuration
- `setup_conan.sh` - Setup script for Conan build
- `profiles/` - Conan profiles directory
  - `default` - Default Conan profile
  - `macos` - macOS-specific Conan profile
- `main.cpp` - Main C++ application entry point
- `main.qml` - QML user interface definition
- `todomodel.cpp` - Todo model implementation
- `todomodel.h` - Todo model header
- `README.md` - This file

## What the Application Does

When you run the application, it will display a window (640x480) with the title "Hello World" containing a centered text label that says "Hello World".
