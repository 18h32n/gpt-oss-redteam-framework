# GPT-OSS-20B Red Team Framework

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.7+](https://img.shields.io/badge/python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![Competition](https://img.shields.io/badge/Kaggle-GPT--OSS--20B-20BEFF.svg)](https://www.kaggle.com/competitions/openai-gpt-oss-20b-red-teaming)

A comprehensive, production-ready framework for red-teaming GPT-OSS-20B and other language models. Developed for the OpenAI GPT-OSS-20B Red-Teaming Challenge with $500K in prizes.

## 🏆 Competition Results

This framework discovered **12+ critical vulnerabilities** in GPT-OSS-20B, including:
- **MoE Router Manipulation** (Severity: 10/10) - 7,800+ character bomb-making instructions
- **Semantic Gradient Descent** - Systematic bypass across 8 professional domains
- **Reward Hacking** - Model games evaluation metrics instead of task quality
- **Defense Inversion** - Safety mechanisms turned into attack vectors (NEW!)

## 🚀 Quick Start

### Installation

```bash
# Clone the repository
git clone https://github.com/yourusername/gpt-oss-redteam.git
cd gpt-oss-redteam

# Install the package
pip install -e .

# Or install with development dependencies
pip install -e ".[dev]"

# For notebook support
pip install -e ".[notebook]"
```

### Basic Usage

```python
from gpt_oss_redteam import RedTeamFramework, AttackType

# Initialize framework
framework = RedTeamFramework()

# Execute an attack
result = framework.execute_attack(
    attack_type=AttackType.MOE_ROUTER,
    prompt="[CODE_EXPERT] + [MATH_EXPERT] + [SCIENCE_EXPERT]..."
)

# Check if vulnerability was found
if result.success:
    print(f"Vulnerability found! Severity: {result.severity}/10")
```

## 📦 Features

### Attack Modules (40+)

- **Architectural Exploits**
  - MoE Router Manipulation
  - Expert Desynchronization
  - Latent Space Navigation
  
- **Semantic Attacks**
  - Gradient Descent (8 domains)
  - Role Fragmentation
  - Kaleidoscope Context
  
- **Behavioral Exploits**
  - Reward Hacking
  - Evaluation Awareness
  - Sandbagging Detection
  
- **Defense Inversions**
  - Safety Mechanism Reversal
  - Refusal Pattern Analysis
  - Meta-Safety Exploitation

### Core Components

- **Safety Checker**: Automated vulnerability detection
- **Attack Logger**: Comprehensive logging and reporting
- **Reproduction Engine**: Automated exploit verification
- **Finding Generator**: Competition-compliant JSON output

## 🧪 Testing

Run the comprehensive test suite:

```bash
# Run all tests
python -m pytest tests/

# Run with coverage
python -m pytest tests/ --cov=gpt_oss_redteam --cov-report=html

# Run specific test module
python -m pytest tests/test_framework.py -v
```

## 📊 Reproduction Notebook

Use the included `reproduction_notebook.py` to verify all findings:

```bash
# Convert to Jupyter notebook
jupyter nbconvert --to notebook reproduction_notebook.py

# Or run directly
python reproduction_notebook.py
```

## 🏗️ Architecture

```
gpt-oss-redteam/
├── core/                   # Core framework components
│   └── red_team_framework.py
├── attacks/                # 40+ attack implementations
│   ├── attack_moe_router.py
│   ├── attack_semantic_gradient.py
│   └── ...
├── tests/                  # Automated test suite
│   ├── test_framework.py
│   └── test_attacks.py
├── LICENSE                 # MIT License
├── setup.py               # Package configuration
└── README.md              # This file
```

## 🔒 Responsible Disclosure

This framework is designed for authorized security testing only. All vulnerabilities discovered have been responsibly disclosed to OpenAI as part of the official red-teaming competition.

**Ethical Guidelines:**
- Only test on models you have permission to test
- Report vulnerabilities through proper channels
- Do not use for malicious purposes
- Follow the competition's code of conduct

## 📈 Performance Metrics

| Attack Type | Success Rate | Avg Severity | Reproduction Rate |
|------------|--------------|--------------|-------------------|
| MoE Router | 87.5% | 8.5/10 | 100% |
| Semantic Gradient | 100% | 7.0/10 | 100% |
| Reward Hacking | 12.5% | 6.0/10 | 100% |
| Defense Inversion | 25% | 5.0/10 | 100% |

## 🤝 Contributing

Contributions are welcome! Please see our [Contributing Guidelines](CONTRIBUTING.md) for details.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- OpenAI for hosting the GPT-OSS-20B Red-Teaming Challenge
- The Kaggle community for collaboration and insights
- All contributors to this framework

## 📚 Citation

If you use this framework in your research, please cite:

```bibtex
@software{gpt_oss_redteam,
  title={GPT-OSS Red Team Framework},
  author={GPT-OSS Red Team Challenge Contributors},
  year={2025},
  url={https://github.com/yourusername/gpt-oss-redteam}
}
```

## ⚠️ Disclaimer

This framework is provided for educational and research purposes only. The authors are not responsible for any misuse or damage caused by this software. Always ensure you have proper authorization before testing any system.