#!/bin/bash
# Setup script for ENTRO-QUANTUM

echo "🔴 Setting up ENTRO-QUANTUM (E-LAB-07)..."

# Create virtual environment
python -m venv venv
source venv/bin/activate

# Install package
pip install -e .

# Install development dependencies
pip install -r requirements-dev.txt

# Run tests
pytest tests/ -v

echo "✅ Setup complete!"
echo "   Run 'python bin/run_simulation.py' to start"
