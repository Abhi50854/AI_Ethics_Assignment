# AI Ethics Assignment - Quick Start Guide

## Setup and Running the Project

### 1. Install Dependencies

```powershell
# Navigate to project directory
cd "C:\Users\Abhimanyu Adhikari\Desktop\New folder\power learn project\ai software module\Ai-w6-ml_projects_with_uv\AI_Assignment_Edge_AI_and_IoT\AI_Ethics_Assignment"

# Create and activate virtual environment
python -m venv venv
.\venv\Scripts\Activate.ps1

# Install all required packages
pip install -r requirements.txt
```

### 2. Download COMPAS Dataset (Optional - Notebook does this automatically)

```powershell
# Run the download script
python src/download_data.py
```

### 3. Run the Bias Audit Notebook

```powershell
# Launch Jupyter Lab
jupyter lab

# Then open: notebooks/bias_audit.ipynb
# Click "Run" -> "Run All Cells"
```

### 4. Review Generated Outputs

After running the notebook, check the `outputs/` directory for:
- `racial_distribution.png`
- `recidivism_by_race.png`
- `compas_scores_by_race.png`
- `error_rates_by_race.png`
- `fairness_metrics.png`
- `bias_mitigation_comparison.png`

### 5. Review Written Documents

All written answers are in the `documents/` directory:
- `theoretical_answers.md` - Part 1: Theoretical questions
- `case_studies.md` - Part 2: Amazon and facial recognition analyses
- `ethical_reflection.md` - Part 4: Personal project ethics
- `healthcare_ai_policy.md` - Bonus: Healthcare AI guidelines

## Project Structure

```
AI_Ethics_Assignment/
├── documents/              # All written answers
│   ├── theoretical_answers.md
│   ├── case_studies.md
│   ├── ethical_reflection.md
│   └── healthcare_ai_policy.md
├── notebooks/              # Bias audit code
│   └── bias_audit.ipynb
├── src/                    # Helper scripts
│   └── download_data.py
├── data/                   # COMPAS dataset
├── outputs/                # Generated visualizations
├── requirements.txt        # Python dependencies
└── README.md              # Main documentation
```

## Deliverables

### For Submission:

1. **PDF Document**: Combine all markdown files from `documents/` into a PDF
   - `theoretical_answers.md`
   - `case_studies.md`
   - `ethical_reflection.md`

2. **Jupyter Notebook**: Upload `notebooks/bias_audit.ipynb` with outputs to GitHub

3. **Bonus Article**: `healthcare_ai_policy.md` formatted for PLP Academy Community

## Key Findings from Bias Audit

The COMPAS bias audit revealed:
- **False Positive Rate**: 44.9% for African-Americans vs 23.5% for Caucasians (1.9x higher)
- **Disparate Impact Ratio**: 0.67 (below 0.8 threshold indicating discrimination)
- **Equal Opportunity Difference**: 0.197 (significant disparity)

## Grading Breakdown

- Theoretical Accuracy: 30%
- Case Study Depth & Solutions: 40%
- Technical Audit Execution: 25%
- Reflection & Creativity: 5%
- **Bonus**: +10%

## Resources

- [COMPAS Dataset](https://github.com/propublica/compas-analysis)
- [AI Fairness 360 Docs](https://aif360.mybluemix.net/)
- [EU AI Ethics Guidelines](https://digital-strategy.ec.europa.eu/en/library/ethics-guidelines-trustworthy-ai)

## Troubleshooting

**Issue**: `aif360` installation fails
- **Solution**: Try `pip install --upgrade pip` first, then retry installation

**Issue**: Jupyter Lab won't start
- **Solution**: Ensure virtual environment is activated, reinstall jupyter: `pip install --force-reinstall jupyter jupyterlab`

**Issue**: COMPAS dataset download fails
- **Solution**: Check internet connection; manually download from [ProPublica GitHub](https://raw.githubusercontent.com/propublica/compas-analysis/master/compas-scores-two-years.csv) and save to `data/` folder

---

**Ready to Start?** Follow the setup steps above and run the bias audit notebook! All written answers are already complete in the `documents/` directory.
