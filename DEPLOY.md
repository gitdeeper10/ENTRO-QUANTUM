
🚀 Deployment Guide for ENTRO-QUANTUM

Package Deployment (PyPI)

Prerequisites

```bash
pip install build twine
```

Build Package

```bash
python -m build
```

Upload to PyPI (Test)

```bash
twine upload --repository testpypi dist/*
```

Upload to PyPI (Production)

```bash
twine upload dist/*
```

---

Docker Deployment

Build Image

```bash
docker build -t entro-quantum:latest .
```

Run Container

```bash
docker run -it --rm entro-quantum:latest --steps 1000 --hbar 0.1
```

Docker Compose

```bash
docker-compose up -d
```

---

CI/CD Pipeline (GitLab CI)

The .gitlab-ci.yml includes:

1. Test - Run unit tests on Python 3.11-3.12
2. Build - Create PyPI package
3. Deploy - Auto-deploy to PyPI on tags

Trigger Deployment

```bash
git tag v1.0.0
git push origin v1.0.0
```

---

Netlify Deployment (Documentation)

Prerequisites

```bash
npm install -g netlify-cli
```

Deploy

```bash
cd Netlify/
netlify deploy --prod
```

Configuration

· Site name: entro-quantum.netlify.app
· Publish directory: Netlify/
· Build command: (none, static site)

---

Repository Mirrors

Update all repositories after changes:

```bash
# GitHub
git push github main

# GitLab
git push gitlab main

# Bitbucket
git push bitbucket main

# Codeberg
git push codeberg main
```

---

Verification

After deployment:

```bash
# Check PyPI
pip install entro-quantum

# Check DOI
curl https://doi.org/10.5281/zenodo.19478805

# Check Website
curl https://entro-quantum.netlify.app
```

---

Troubleshooting

Issue Solution
PyPI upload fails Check .pypirc credentials
Docker build fails Update base image version
Netlify deploy fails Verify Netlify/index.html

---

Rollback

PyPI

```bash
twine upload --skip-existing dist/entro-quantum-0.9.0.tar.gz
```

Docker

```bash
docker tag entro-quantum:v0.9.0 entro-quantum:latest
```

Netlify

Use Netlify dashboard to revert to previous deploy

---

For production deployments, ensure all tests pass and documentation is up to date.
