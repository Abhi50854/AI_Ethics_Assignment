# AI Ethics Assignment: Designing Responsible and Fair AI Systems 🌍⚖️

## Overview

This project is a comprehensive AI Ethics assignment that evaluates understanding of AI ethics principles, ability to identify and mitigate biases, and skill in applying ethical frameworks to real-world scenarios.

## Assignment Objectives

- **Part 1 (30%)**: Theoretical Understanding - Algorithmic bias, transparency, explainability, GDPR, ethical principles
- **Part 2 (40%)**: Case Study Analysis - Amazon hiring tool bias, facial recognition in policing
- **Part 3 (25%)**: Practical Audit - COMPAS dataset bias analysis using AI Fairness 360
- **Part 4 (5%)**: Ethical Reflection - Personal project ethics evaluation
- **Bonus (10%)**: Healthcare AI Policy - Draft ethical guidelines for healthcare AI

## Project Structure

```
AI_Ethics_Assignment/
├── data/                           # COMPAS dataset and other data files
├── notebooks/                      # Jupyter notebooks for bias audit
│   └── bias_audit.ipynb           # Main bias analysis notebook
├── src/                           # Python scripts for analysis
├── outputs/                       # Generated visualizations and reports
├── documents/                     # Written answers and case studies
│   ├── theoretical_answers.md    # Part 1: Theoretical questions
│   ├── case_studies.md           # Part 2: Case study analyses
│   ├── ethical_reflection.md     # Part 4: Personal reflection
│   └── healthcare_ai_policy.md   # Bonus: Healthcare AI guideline
├── requirements.txt              # Python dependencies
└── README.md                     # This file
```

## Setup Instructions

### 1. Create Virtual Environment

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1
```

### 2. Install Dependencies

```powershell
pip install -r requirements.txt
```

### 3. Run Jupyter Notebook

```powershell
jupyter lab
```

Then open `notebooks/bias_audit.ipynb` to run the bias analysis.

## Tools & Resources

- **Libraries**: AI Fairness 360, Pandas, Matplotlib, Seaborn
- **Dataset**: [COMPAS Recidivism Dataset](https://github.com/propublica/compas-analysis)
- **Frameworks**: [EU Ethics Guidelines for Trustworthy AI](https://digital-strategy.ec.europa.eu/en/library/ethics-guidelines-trustworthy-ai)
- **AI Fairness 360**: [GitHub Repository](https://github.com/Trusted-AI/AIF360)

## Key Fairness Metrics

The bias audit analyzes:
- **Disparate Impact Ratio**: Ratio of favorable outcomes between groups
- **Equal Opportunity Difference**: Difference in true positive rates
- **False Positive Rate Disparity**: Difference in false positive rates by race

## Deliverables

1. **Written Answers (PDF)**: Theoretical questions, case studies, and reflections
2. **Code & Visualizations**: Jupyter notebook with bias audit
3. **Bonus Document**: Healthcare AI ethics guideline (optional)

## Grading Rubric

| Criteria | Weight |
|----------|--------|
| Theoretical Accuracy | 30% |
| Case Study Depth & Solutions | 40% |
| Technical Audit Execution | 25% |
| Reflection & Creativity | 5% |
| **Bonus Task** | **+10%** |

## References

- ProPublica's COMPAS Analysis: [Machine Bias](https://www.propublica.org/article/machine-bias-risk-assessments-in-criminal-sentencing)
- IBM AI Fairness 360: [Documentation](https://aif360.mybluemix.net/)
- EU Ethics Guidelines: [Trustworthy AI](https://digital-strategy.ec.europa.eu/en/library/ethics-guidelines-trustworthy-ai)
- GDPR Official Text: [EUR-Lex](https://eur-lex.europa.eu/eli/reg/2016/679/oj)

## Why This Matters

- **Societal Impact**: Ethical AI prevents harm and fosters trust in technology
- **Career Skill**: Employers prioritize ethical competency in AI roles
- **Human-Centric AI**: Building AI that serves humanity fairly and responsibly

---

**Deadline**: 7 days from assignment start

**Pro Tip**: Start with fairness metrics like disparate impact ratio and equal opportunity difference. Small steps lead to big ethical wins! 🔍
