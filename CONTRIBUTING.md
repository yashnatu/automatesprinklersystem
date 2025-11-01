# Contributing to Smart Sprinkler System

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## 🎯 Ways to Contribute

- 🐛 Report bugs
- 💡 Suggest new features
- 📝 Improve documentation
- 🔧 Submit bug fixes
- ✨ Implement new features
- 🧪 Write tests
- 🌍 Add translations

## 🚀 Getting Started

### 1. Fork the Repository

Click the "Fork" button at the top right of the repository page.

### 2. Clone Your Fork

```bash
git clone https://github.com/YOUR_USERNAME/sprinklersystem.git
cd sprinklersystem
```

### 3. Set Up Development Environment

```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment file
cp .env.example .env
# Edit .env and add your API key
```

### 4. Create a Branch

```bash
git checkout -b feature/your-feature-name
# or
git checkout -b fix/your-bug-fix
```

## 💻 Development Guidelines

### Code Style

- Follow [PEP 8](https://pep8.org/) for Python code
- Use meaningful variable and function names
- Add docstrings to functions and classes
- Keep functions small and focused

### Example:

```python
def calculate_water_savings(duration: int, flow_rate: float) -> Dict:
    """
    Calculate water savings from skipping a watering session.
    
    Args:
        duration: Minutes of watering that were skipped
        flow_rate: Liters per minute flow rate
        
    Returns:
        Dictionary with savings estimates
    """
    water_saved = duration * flow_rate
    return {
        'water_saved_liters': water_saved,
        'water_saved_gallons': water_saved * 0.264172
    }
```

### Commit Messages

Use clear, descriptive commit messages:

```bash
# Good
git commit -m "Add GPS location feature for automatic positioning"
git commit -m "Fix zone drawing not appearing on map"
git commit -m "Update documentation for location management"

# Bad
git commit -m "Update"
git commit -m "Fix bug"
git commit -m "Changes"
```

### Testing

Test your changes thoroughly:

1. **Manual testing**: Run the system and test affected features
2. **Dry-run mode**: Test without hardware first
3. **Multiple browsers**: Test dashboard in different browsers
4. **Mobile testing**: Check responsive design

```bash
# Run in dry-run mode
export DRY_RUN_MODE=true
python3 main.py
```

## 📝 Pull Request Process

### 1. Update Documentation

If your change affects user-facing features:
- Update `README.md`
- Update relevant documentation in `docs/`
- Add examples if applicable

### 2. Test Your Changes

- Ensure the system starts without errors
- Test all affected functionality
- Check for console errors in browser
- Verify mobile responsiveness

### 3. Submit Pull Request

1. Push your changes to your fork:
```bash
git push origin feature/your-feature-name
```

2. Go to the original repository and click "New Pull Request"

3. Fill out the PR template with:
   - **Description**: What does this PR do?
   - **Motivation**: Why is this change needed?
   - **Testing**: How was this tested?
   - **Screenshots**: If UI changes, include before/after
   - **Breaking changes**: Any breaking changes?

### 4. PR Title Format

```
[Feature] Add GPS location auto-detection
[Fix] Resolve zone drawing rendering issue
[Docs] Update installation instructions
[Refactor] Improve weather service error handling
```

## 🐛 Reporting Bugs

### Before Reporting

1. Check if the bug has already been reported
2. Make sure you're using the latest version
3. Try to reproduce in dry-run mode

### Bug Report Template

```markdown
**Describe the bug**
A clear description of what the bug is.

**To Reproduce**
Steps to reproduce the behavior:
1. Go to '...'
2. Click on '...'
3. See error

**Expected behavior**
What you expected to happen.

**Screenshots**
If applicable, add screenshots.

**Environment:**
- OS: [e.g. macOS 13.0]
- Python version: [e.g. 3.10.5]
- Browser: [e.g. Chrome 120]

**Console output**
```
Paste relevant console output here
```

**Additional context**
Any other relevant information.
```

## 💡 Feature Requests

### Before Requesting

1. Check if the feature has already been requested
2. Consider if it fits the project scope
3. Think about implementation complexity

### Feature Request Template

```markdown
**Feature Description**
Clear description of the proposed feature.

**Use Case**
Why is this feature needed? What problem does it solve?

**Proposed Solution**
How do you envision this working?

**Alternatives Considered**
What other solutions have you considered?

**Additional Context**
Mockups, examples, or references.
```

## 📋 Development Areas

### High Priority

- [ ] Add unit tests for core modules
- [ ] Implement CI/CD pipeline
- [ ] Add database support for larger installations
- [ ] Multi-user authentication
- [ ] Mobile app (React Native)

### Medium Priority

- [ ] Additional weather service integrations
- [ ] Zone templates and presets
- [ ] Advanced scheduling rules
- [ ] Weather station integration
- [ ] Email/SMS notifications

### Low Priority

- [ ] Internationalization (i18n)
- [ ] Theme customization
- [ ] Voice control integration
- [ ] Machine learning predictions
- [ ] Community zone sharing

## 🔍 Code Review Process

### What We Look For

✅ **Functionality**: Does it work as intended?  
✅ **Code quality**: Is it clean and maintainable?  
✅ **Documentation**: Is it well-documented?  
✅ **Testing**: Has it been tested?  
✅ **Compatibility**: Does it break existing features?  

### Review Timeline

- Simple fixes: 1-3 days
- New features: 3-7 days
- Major changes: 1-2 weeks

## 🏗️ Project Structure

```
sprinklersystem/
├── *.py                   # Core Python modules
├── config.yaml            # User configuration
├── templates/             # HTML templates
├── docs/                  # Documentation
├── data/                  # Runtime data (gitignored)
└── tests/                 # Unit tests (to be added)
```

### Key Modules

- **main.py**: Application entry point
- **weather_service.py**: Weather API integration
- **sprinkler_optimizer.py**: Optimization logic
- **scheduler.py**: Scheduling system
- **web_app.py**: Flask dashboard
- **config_loader.py**: Configuration management
- **data_logger.py**: Data persistence

## 🎨 UI/UX Guidelines

### Design Principles

- **Simple**: Easy to understand and use
- **Responsive**: Works on all devices
- **Fast**: Quick load times and interactions
- **Accessible**: Keyboard navigation, screen readers
- **Consistent**: Uniform design language

### Adding UI Features

1. Match existing design style
2. Use consistent color scheme
3. Add mobile responsiveness
4. Test on multiple devices
5. Consider accessibility

## 📚 Documentation

### Documentation Standards

- **Clear**: Easy to understand
- **Complete**: Cover all features
- **Examples**: Provide code examples
- **Screenshots**: Visual aids where helpful
- **Updated**: Keep in sync with code

### Documentation Structure

- **README.md**: Project overview
- **QUICKSTART.md**: Getting started guide
- **docs/*.md**: Feature-specific guides
- **Code comments**: Inline documentation
- **Docstrings**: Function/class documentation

## ❓ Questions?

- **General questions**: [GitHub Discussions](https://github.com/yourusername/sprinklersystem/discussions)
- **Bug reports**: [GitHub Issues](https://github.com/yourusername/sprinklersystem/issues)
- **Feature requests**: [GitHub Issues](https://github.com/yourusername/sprinklersystem/issues)

## 🙏 Recognition

Contributors will be:
- Added to CONTRIBUTORS.md
- Mentioned in release notes
- Credited in relevant documentation

## 📜 Code of Conduct

By participating in this project, you agree to abide by our [Code of Conduct](CODE_OF_CONDUCT.md).

---

Thank you for contributing! Every contribution, no matter how small, helps make this project better. 💧

