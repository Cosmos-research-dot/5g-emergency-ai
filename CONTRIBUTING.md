# Contributing to 5G Emergency AI

We welcome contributions from paramedics, data scientists, clinicians, and technologists who want to improve emergency response. This document outlines how to contribute.

## Code of Conduct

- Be respectful and inclusive
- Focus on patient safety and outcomes
- Prioritize transparency and ethics
- Question assumptions and biases
- Share knowledge openly

## Getting Started

### Prerequisites
- Git
- Node.js 14+
- Python 3.8+
- Docker & Docker Compose (for testing)

### Development Setup

```bash
# Clone repository
git clone https://github.com/5g-emergency/ai-features.git
cd 5g-emergency-ai

# Install dependencies
pip install -r requirements.txt
npm install

# Create .env file
cp .env.example .env

# Start development environment
docker-compose up
```

## Development Workflow

### 1. Create Feature Branch
```bash
git checkout -b feature/your-feature-name
```

### 2. Make Changes
- Write code following project style guides
- Add tests for new functionality
- Update documentation

### 3. Run Tests
```bash
# Unit tests
npm test
pytest tests/

# Integration tests
npm run test:integration

# Coverage
npm run test:coverage
```

### 4. Commit Changes
```bash
git add .
git commit -m "feat: clear description of changes"
```

Commit message format:
- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `test:` Tests
- `refactor:` Code reorganization
- `perf:` Performance improvement
- `chore:` Build/dependency updates

### 5. Push & Create Pull Request
```bash
git push origin feature/your-feature-name
```

## Contribution Types

### Bug Reports
1. Check existing issues first
2. Describe steps to reproduce
3. Include error messages and logs
4. Specify environment (OS, Python version, Node version)

### Feature Requests
1. Describe the use case
2. Explain expected behavior
3. Discuss implementation approach
4. Consider privacy/security implications

### Code Contributions

#### ML Model Improvements
- Aim for accuracy/fairness improvements
- Include cross-validation results
- Test on diverse demographic groups
- Document changes and reasons
- Update model documentation

#### API Enhancements
- Add validation for new endpoints
- Include error handling
- Write integration tests
- Update API documentation
- Add rate limiting as needed

#### Bug Fixes
- Add test case that reproduces bug
- Fix the issue
- Verify no regression
- Update relevant documentation

#### Documentation
- Clear and accurate writing
- Include examples
- Update table of contents
- Check for broken links

### Code Review Guidelines

When reviewing code:
1. **Functionality**: Does it work correctly?
2. **Testing**: Is it adequately tested?
3. **Performance**: Does it meet speed requirements?
4. **Security**: Are there vulnerabilities?
5. **Privacy**: HIPAA/GDPR compliant?
6. **Fairness**: Bias detection performed?
7. **Readability**: Is it understandable?
8. **Documentation**: Is it documented?

## Testing Requirements

### New Features Must Include:
- ✅ Unit tests (>80% coverage)
- ✅ Integration tests
- ✅ Edge case tests
- ✅ Performance tests (for critical paths)

### ML Model Changes Must Include:
- ✅ Training/evaluation code
- ✅ Cross-validation results
- ✅ Fairness analysis (demographic breakdown)
- ✅ Calibration checks
- ✅ Ablation studies (feature importance)

### API Changes Must Include:
- ✅ Endpoint tests
- ✅ Input validation tests
- ✅ Error handling tests
- ✅ Rate limit tests

## Documentation Standards

### Code Comments
```python
def predict_risk(patient_data):
    """
    Predict patient outcome risk.
    
    Args:
        patient_data (dict): Patient vitals and demographics
        - age (int): Patient age 18-95
        - heart_rate (int): HR 40-180 bpm
        - oxygen_saturation (int): SpO2 60-100%
        
    Returns:
        dict: Prediction results with risk_score, confidence
        
    Raises:
        ValueError: If required fields missing
        
    Examples:
        >>> risk = predict_risk({'age': 65, 'hr': 95, ...})
        >>> risk['risk_score']
        45
    """
```

### API Documentation
- Include endpoint description
- List all parameters with types
- Provide request/response examples
- Document error responses
- Include example curl commands

## Release Process

### Version Numbering
We use Semantic Versioning (MAJOR.MINOR.PATCH):
- MAJOR: Breaking changes (retraining required)
- MINOR: New features (backward compatible)
- PATCH: Bug fixes (no retraining)

### Release Checklist
- [ ] All tests passing
- [ ] Code reviewed and approved
- [ ] Fairness audit completed
- [ ] Documentation updated
- [ ] CHANGELOG updated
- [ ] Version bumped
- [ ] Release notes drafted
- [ ] Deployed to staging
- [ ] Smoke tests on staging
- [ ] Deployed to production
- [ ] Post-deployment monitoring

## Ethical Guidelines

When contributing, consider:

### Privacy
- No patient PII in code/comments
- No hardcoded test data with real info
- HIPAA compliance verified

### Fairness
- Model changes tested for bias
- Demographic breakdown documented
- Fairness metrics included in reports
- No discriminatory decision logic

### Safety
- Critical bug fixes prioritized
- Unsafe code rejected
- Security vulnerabilities patched immediately
- Patient safety impact assessed

### Transparency
- Changes documented openly
- Limitations acknowledged
- Trade-offs explained
- Uncertainties quantified

## Community Guidelines

### Collaborative Spirit
- Assume good intentions
- Help other contributors
- Share knowledge
- Ask questions

### Inclusive Language
- Use gender-neutral pronouns
- Avoid jargon without explanation
- Be respectful of backgrounds
- Welcome diverse perspectives

### Recognition
- All contributors acknowledged in CHANGELOG
- Regular contributor spotlights
- Commit history preserved
- Open source attribution

## Resources

### Documentation
- [API Documentation](docs/API_DOCUMENTATION.md)
- [ML Model Guide](docs/MODEL_DOCUMENTATION.md)
- [Ethics Guide](docs/ETHICS_AND_COMPLIANCE.md)
- [Deployment Guide](docs/DEPLOYMENT_GUIDE.md)

### Learning
- [scikit-learn Documentation](https://scikit-learn.org/)
- [Express.js Guide](https://expressjs.com/)
- [PostgreSQL Docs](https://www.postgresql.org/docs/)
- [Kubernetes Docs](https://kubernetes.io/docs/)

### Community
- GitHub Issues: Questions & discussions
- GitHub Discussions: Ideas & feedback
- Email: ai-team@5g-emergency.org
- Slack: [Join our workspace](https://5g-emergency.slack.com)

## Getting Help

- **Questions?** Open a GitHub Discussion
- **Bug?** File a GitHub Issue
- **Security?** Email security@5g-emergency.org (don't open public issue)
- **Urgent?** Contact ai-team@5g-emergency.org

## Recognition

Contributors are recognized in:
- CHANGELOG.md
- Project README
- Annual impact report
- Conference talks/publications (if applicable)

Thank you for contributing to better emergency response! 🚑❤️
