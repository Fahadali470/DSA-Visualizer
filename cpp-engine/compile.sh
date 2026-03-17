#!/bin/bash
echo "Compiling DSA Engine..."
make clean
make
if [ $? -eq 0 ]; then
    echo "Compilation successful!"
    echo "Binary location: bin/dsa_engine"
else
    echo "Compilation failed!"
    exit 1
fi
