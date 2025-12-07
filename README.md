# QML Hello World

A simple Qt QML C++ application that displays a "Hello World" message in a window.

## Dependencies

This project requires the following dependencies:

### Qt6
The application uses Qt6 with QML support. You need Qt6 development libraries installed on your system.

#### Installation on macOS (using Homebrew)
```bash
brew install qt@6
```

**Notes for macOS Qt6 installation:**

1. **Homebrew is the recommended method** - It automatically handles dependencies and PATH configuration.

2. **Alternative installation methods:**
   - **Qt Online Installer**: Download from https://www.qt.io/download - Choose the open source version and select Qt 6.x.x for macOS.
   - **MacPorts**: `sudo port install qt6-qtbase qt6-qtdeclarative`

3. **Common issues and solutions:**
   - If CMake can't find Qt6, you might need to add Qt6 to your PATH:
     ```bash
     export PATH="/opt/homebrew/lib/cmake/Qt6:$PATH"
     ```
   - For Apple Silicon Macs (M1/M2), ensure you're using the arm64 version of Homebrew.

4. **Verification:**
   After installation, verify Qt6 is available:
   ```bash
   brew list qt@6
   qmake6 --version  # Should show Qt 6.x.x
   ```

5. **Qt Creator (optional):**
   If you want the full Qt development environment:
   ```bash
   brew install qt-creator
   ```

6. **Uninstallation:**
   ```bash
   brew uninstall qt@6
   ```

#### Installation on Ubuntu/Debian
```bash
sudo apt update
sudo apt install qt6-base-dev qt6-declarative-dev cmake build-essential
```

#### Installation on Windows
Download and install Qt6 from the official Qt website: https://www.qt.io/download

### CMake
CMake is used as the build system. Version 3.16 or higher is required.

#### Installation on macOS (using Homebrew)
```bash
brew install cmake
```

#### Installation on Ubuntu/Debian
```bash
sudo apt install cmake
```

#### Installation on Windows
Download from: https://cmake.org/download/

### C++ Compiler
A C++17 compatible compiler is required:
- GCC 7+ (Linux)
- Clang 5+ (macOS/Linux)
- MSVC 2017+ (Windows)

## Building and Running

1. Clone or download this project
2. Create a build directory:
   ```bash
   mkdir build
   cd build
   ```

3. Configure the project with CMake:
   ```bash
   cmake ..
   ```

4. Build the project:
   ```bash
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

## Project Structure

- `CMakeLists.txt` - CMake build configuration
- `main.cpp` - Main C++ application entry point
- `main.qml` - QML user interface definition
- `README.md` - This file

## What the Application Does

When you run the application, it will display a window (640x480) with the title "Hello World" containing a centered text label that says "Hello World".
