# Contributing to Ansible Lens

Thank you for your interest in contributing to Ansible Lens! This document provides guidelines and instructions for contributing.

## Code of Conduct

- Be respectful and inclusive
- Welcome newcomers and help them get started
- Focus on constructive feedback
- Respect differing viewpoints and experiences

## How to Contribute

### Reporting Bugs

1. Check if the bug has already been reported in [Issues](https://github.com/joeywashburn/ansible-lens/issues)
2. If not, create a new issue with:
   - Clear, descriptive title
   - Steps to reproduce
   - Expected vs actual behavior
   - Environment details (OS, Python version, deployment method)
   - Screenshots if applicable

### Suggesting Enhancements

1. Check existing [Issues](https://github.com/joeywashburn/ansible-lens/issues) and [Discussions](https://github.com/joeywashburn/ansible-lens/discussions)
2. Create an issue with:
   - Clear description of the enhancement
   - Use cases and benefits
   - Possible implementation approach

### Pull Requests

1. **Fork** the repository
2. **Create a branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```
3. **Make your changes**:
   - Follow the coding style (PEP 8 for Python)
   - Add tests if applicable
   - Update documentation
4. **Test your changes**:
   ```bash
   # Run locally
   python3 test_webhook.py

   # Test Docker build
   docker-compose up --build
   ```
5. **Commit** with clear messages:
   ```bash
   git commit -m "Add feature: brief description"
   ```
6. **Push** to your fork:
   ```bash
   git push origin feature/your-feature-name
   ```
7. **Create a Pull Request**

   to the `main` branch

## Development Setup

### Local Development

```bash
# Clone the repository
git clone https://github.com/joeywashburn/ansible-lens.git
cd ansible-lens

# Create virtual environment
python3 -m venv venv
source venv/bin/activate

# Install dependencies (modern - recommended)
pip install -e ".[dev]"

# OR use traditional requirements files
pip install -r requirements.txt
pip install -r requirements-dev.txt

# Run the application
uvicorn app.main:app --reload
```

**Why `pip install -e ".[dev]"`?**
- Installs from `pyproject.toml` (modern Python standard)
- Includes dev dependencies (requests, black, pytest, etc.)
- Editable install (`-e`) means changes are immediately available
- Works with tools like `uv` for faster installs

### Docker Development

```bash
# Build and run
docker-compose up --build

# View logs
docker-compose logs -f app

# Stop
docker-compose down
```

### Testing

Send test webhooks:
```bash
python3 test_webhook.py
```

## Project Structure

```
ansible_lens/
├── app/
│   ├── main.py              # FastAPI application
│   ├── models.py            # Database models
│   ├── config.py            # Configuration
│   ├── report_processor.py  # Data transformation
│   └── templates/           # HTML templates
├── helm/                    # Kubernetes Helm charts
├── docker-compose.yml       # Docker setup
├── Dockerfile              # Container image
└── requirements.txt        # Python dependencies
```

## Coding Guidelines

### Python

- Follow PEP 8
- Use type hints where possible
- Write docstrings for functions and classes
- Keep functions focused and small
- Use meaningful variable names

### HTML/CSS

- Use Bootstrap classes when possible
- Ensure responsive design (mobile-friendly)
- Test in both light and dark modes
- Follow accessibility best practices

### Git Commits

- Use present tense ("Add feature" not "Added feature")
- Start with a verb ("Fix", "Add", "Update", "Remove")
- Keep first line under 50 characters
- Add detailed description if needed

Examples:
```
Good:
- Add dark mode toggle to navbar
- Fix database connection timeout issue
- Update Helm chart values for OLAM

Bad:
- fixed stuff
- updates
- various changes
```

## Adding Support for New Platforms

To add support for a new automation platform (beyond OLAM/AWX):

1. Add platform config in `app/config.py`
2. Create `values-yourplatform.yaml` in the Helm chart
3. Update documentation
4. Test webhook compatibility
5. Submit PR with examples

## Testing Checklist

Before submitting a PR, ensure:

- [ ] Code runs locally without errors
- [ ] Docker build succeeds
- [ ] Test webhooks work
- [ ] UI works in light and dark modes
- [ ] UI is responsive (mobile, tablet, desktop)
- [ ] No console errors in browser
- [ ] Documentation is updated
- [ ] Commit messages are clear

## Release Process

(For maintainers)

1. Update version in `helm/ansible-lens/Chart.yaml`
2. Update CHANGELOG.md
3. Create git tag: `git tag v1.x.x`
4. Push tag: `git push origin v1.x.x`
5. Create GitHub release with notes

## Questions?

- Open a [Discussion](https://github.com/joeywashburn/ansible-lens/discussions)
- Join our community chat (if applicable)
- Email maintainers (if applicable)

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

Thank you for making Ansible Lens better!
