#!/bin/bash
# Helper script to run the book generator

# Get the directory where this script is located
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
cd "$DIR"

# Check if venv exists
if [ -d "venv" ]; then
    echo "🔌 Using virtual environment..."
    PYTHON_EXEC="venv/bin/python3"
    PIP_EXEC="venv/bin/pip"
else
    echo "⚠️  No 'venv' directory found! Using system python..."
    PYTHON_EXEC="python3"
    PIP_EXEC="pip"
fi

# Check for required dependencies
for pkg in python-docx numpy matplotlib weasyprint; do
    if ! $PIP_EXEC show $pkg > /dev/null 2>&1; then
        echo "📦 Installing missing dependency: $pkg..."
        $PIP_EXEC install $pkg
    fi
done

# Run the generator
echo "🚀 Starting Book Generator..."
echo "🐍 Python: $($PYTHON_EXEC -c 'import sys; print(sys.executable)')"
$PYTHON_EXEC -m src.interactive_main
