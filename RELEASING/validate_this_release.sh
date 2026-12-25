#!/usr/bin/env bash


# Function to determine Python command
get_python_command() {
    if command -v python3 &>/dev/null; then
        echo "python3"
    else
        echo "python"
    fi
}

# Function to determine Pip command
get_pip_command() {
    if command -v pip3 &>/dev/null; then
        echo "pip3"
    else
        echo "pip"
    fi
}

PYTHON=$(get_python_command)
PIP=$(get_pip_command)

# Get the release directory's path. If you unzip an Apache release and just run the npm script to validate the release, this will be a file name like `apache_superset-x.x.xrcx-source.tar.gz`
RELEASE_ZIP_PATH="../../$(basename "$(dirname "$(pwd)")")-source.tar.gz"

# Install dependencies from requirements.txt if the file exists
if [ -f "path/to/requirements.txt" ]; then
    echo "Installing Python dependencies..."
    $PYTHON -m $PIP install -r path/to/requirements.txt
fi

# Run the Python script with the parent directory name as an argument
$PYTHON ../RELEASING/verify_release.py "$RELEASE_ZIP_PATH"
