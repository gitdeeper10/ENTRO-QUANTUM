
📦 Installation Guide for ENTRO-QUANTUM

Quick Install (PyPI)

```bash
pip install entro-quantum
```

Install from Source

Clone Repository

```bash
# GitHub
git clone https://github.com/gitdeeper10/ENTRO-QUANTUM.git
cd ENTRO-QUANTUM

# OR GitLab
git clone https://gitlab.com/gitdeeper10/ENTRO-QUANTUM.git
cd ENTRO-QUANTUM

# OR Codeberg
git clone https://codeberg.org/gitdeeper10/entro-quantum.git
cd entro-quantum
```

Install in Development Mode

```bash
pip install -e .
```

Install with Development Dependencies

```bash
pip install -e .[dev]
# OR
pip install -r requirements-dev.txt
```

---

Requirements

Package Version Required
Python 3.11+ ✅ Yes
numpy (optional) ❌ No (pure Python fallback)
cmath standard ✅ Yes (for complex numbers)
pytest 7.0+ ⚠️ Testing only

No external dependencies required

ENTRO-QUANTUM is pure Python and works without NumPy!

---

Verify Installation

```python
import entro_quantum
print(entro_quantum.__version__)  # 1.0.0
print(entro_quantum.__doi__)      # 10.5281/zenodo.19478805
```

```bash
# Run quick test
python bin/run_simulation.py --steps 100 --verbose
```

---

Platform Support

Platform Support
Linux ✅ Fully tested
macOS ✅ Compatible
Windows ✅ Compatible
Termux (Android) ✅ Compatible

---

Docker Installation

```bash
docker pull gitdeeper10/entro-quantum:latest
docker run --rm entro-quantum --help
```

---

Uninstall

```bash
pip uninstall entro-quantum
```

---

Troubleshooting

Import Error

```bash
# Reinstall with force
pip install --force-reinstall entro-quantum
```

Permission Issues (Linux/macOS)

```bash
pip install --user entro-quantum
```

Python Version Check

```bash
python --version  # Must be 3.11+
```

---

Next Steps

· Read the README.md
· Run examples in examples/ directory
· Join the community discussions

---

For issues, open a ticket on GitHub/GitLab.
