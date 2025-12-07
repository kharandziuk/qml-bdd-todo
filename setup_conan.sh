#!/bin/bash

# Setup script for Conan 2 integration
# This script helps set up Conan 2 for the project

set -e

echo "Setting up Conan 2 for QML Hello World project..."

# Check if Conan is installed
if ! command -v conan &> /dev/null; then
    echo "Conan is not installed. Please install Conan 2 first:"
    echo "  pip install conan"
    echo "  # or"
    echo "  brew install conan"
    exit 1
fi

echo "Conan version: $(conan --version)"

# Check if default profile exists, create one if not
if ! conan profile list | grep -q "default"; then
    echo "Creating default Conan profile..."
    conan profile detect --force
else
    echo "Default Conan profile already exists"
fi

# Add conancenter remote if not already added
if ! conan remote list | grep -q conancenter; then
    echo "Adding conancenter remote..."
    conan remote add conancenter https://center.conan.io
else
    echo "conancenter remote already exists"
fi

# Create build directory if it doesn't exist
if [ ! -d "build" ]; then
    echo "Creating build directory..."
    mkdir build
fi

cd build

echo "Installing dependencies with Conan..."
conan install .. --build=missing

echo "Configuring project with CMake..."
cmake .. -DCMAKE_TOOLCHAIN_FILE=conan_toolchain.cmake

echo "Setup complete! You can now build the project with:"
echo "  cd build"
echo "  make"
