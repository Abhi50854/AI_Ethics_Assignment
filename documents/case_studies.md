# Part 2: Case Study Analysis (40%)

## Case 1: Biased Hiring Tool - Amazon's AI Recruiting System

### Background

In 2018, Reuters reported that Amazon had abandoned an AI recruiting tool that showed bias against women. The system, developed to automate resume screening and candidate ranking, was trained on resumes submitted to Amazon over a 10-year period. Since the technology industry, and Amazon specifically, had been historically male-dominated, the training data predominantly consisted of male candidates' resumes. The algorithm learned to penalize resumes containing words like "women's" (as in "women's chess club") and downgraded graduates from two all-women's colleges.

---

### Task 1: Identify the Source of Bias

The bias in Amazon's AI recruiting tool stemmed from multiple interconnected sources:

#### **Primary Source: Biased Training Data**

The fundamental source of bias was the **historical imbalance in the training dataset**. The algorithm was trained on resumes submitted to Amazon over a decade, during which the company's workforce was heavily male-dominated, particularly in technical roles. The training data reflected:

- **Gender disparity**: The majority of historical hires were men, particularly for technical positions
- **Historical discrimination**: Past hiring decisions may have incorporated conscious or unconscious gender bias
- **Self-selection bias**: Fewer women applied to Amazon historically due to industry culture and perception

When the AI system learned patterns from this data, it essentially learned to replicate the gender imbalance, interpreting "male" characteristics as indicators of successful candidates simply because most past successful candidates were male.

#### **Secondary Source: Inappropriate Feature Correlation**

The algorithm identified correlations between certain resume features and hiring success, but many of these correlations were spurious or discriminatory:

- **Gendered language**: Words like "women's" in "women's chess club" became negative signals
- **Educational institutions**: Graduates from all-women's colleges were systematically downgraded
- **Activity patterns**: Professional activities or volunteer work more common among women may have been devalued
- **Writing style**: Research suggests men and women may use different language patterns in resumes; the algorithm may have learned to prefer "male" communication styles

#### **Tertiary Source: Model Design and Objective Function**

The system's design prioritized **pattern replication over fairness**:

- The objective was to identify candidates similar to past successful hires, inherently perpetuating existing patterns
- No fairness constraints were incorporated into the model architecture
- The evaluation metrics focused solely on predictive accuracy in matching historical hiring decisions, not on equitable outcomes

#### **Structural Source: Lack of Diverse Development Team and Oversight**

- Insufficient diversity in the AI development team may have led to blind spots in recognizing potential gender bias
- Inadequate ethical review processes failed to catch the bias before deployment
- No robust bias testing protocols were in place during development

---

### Task 2: Propose Three Fixes to Make the Tool Fairer

#### **Fix 1: Curate and Augment Training Data for Balance**

**Implementation:**
- **Data balancing**: Ensure the training dataset has proportional representation of candidates across gender, race, and other protected characteristics
- **Temporal weighting**: Give more weight to recent hiring data if recent hiring practices were more equitable
- **Synthetic data generation**: Create synthetic resumes representing qualified candidates from underrepresented groups to supplement the dataset
- **Remove biased historical decisions**: Exclude data from periods when hiring practices were demonstrably discriminatory
- **External benchmarking**: Incorporate resumes from successful professionals at other companies to reduce Amazon-specific historical bias

**Rationale**: By ensuring the training data represents diverse qualified candidates equally, the algorithm learns from a more equitable foundation rather than perpetuating historical imbalances.

**Challenges**: Must carefully validate that balanced data still represents genuinely qualified candidates; synthetic data must be realistic.

---

#### **Fix 2: Implement Fairness Constraints and Bias Mitigation Techniques**

**Implementation:**
- **Adversarial debiasing**: Train the model with an adversarial component that penalizes it when protected attributes (gender, race) can be inferred from its predictions
- **Fairness constraints**: Add mathematical constraints requiring equal opportunity (similar true positive rates across groups) or demographic parity (similar acceptance rates across groups)
- **Protected attribute masking**: Remove or obfuscate gender-identifying information:
  - Strip gendered pronouns and titles
  - Remove names of gender-specific organizations (women's colleges, women's clubs)
  - Anonymize candidate names that may signal gender
- **Counterfactual fairness**: Test whether changing only gender-related attributes (e.g., "women's chess club" to "chess club") would change the prediction; if so, adjust the model
- **Calibration**: Ensure prediction scores are calibrated across demographic groups (a score of 0.8 should mean the same likelihood of success regardless of gender)

**Rationale**: These technical interventions directly address the model's learned biases by making it mathematically difficult or impossible for the algorithm to discriminate based on protected characteristics.

**Challenges**: May involve tradeoffs with predictive accuracy; requires careful selection of appropriate fairness definitions for the context.

---

#### **Fix 3: Human-in-the-Loop with Diverse Review Panels and Transparency**

**Implementation:**
- **Algorithm as assistive, not decisive**: Position the AI as a decision-support tool that suggests candidates but requires human final decisions
- **Diverse review committees**: Ensure hiring panels reviewing AI-suggested candidates are diverse in gender, race, and background
- **Transparent scoring**: Provide explainable AI outputs showing which resume features contributed to each candidate's score
- **Bias alerts**: Implement real-time monitoring that flags when the algorithm's recommendations show demographic imbalance
- **Regular audits**: Conduct quarterly bias audits comparing AI recommendations against actual hiring outcomes across demographic groups
- **Candidate feedback**: Allow rejected candidates to request explanations and challenge decisions
- **Override mechanisms**: Enable human reviewers to easily override AI recommendations and document reasons

**Rationale**: Human oversight by diverse teams can catch biased recommendations the algorithm makes, while transparency enables accountability and continuous improvement.

**Challenges**: Requires ongoing training for human reviewers to recognize bias; transparency must balance candidate privacy; can be resource-intensive.

---

### Task 3: Suggest Metrics to Evaluate Fairness Post-Correction

To rigorously assess whether the fixes have made the hiring tool fairer, implement a comprehensive evaluation framework using multiple complementary metrics:

#### **1. Demographic Parity (Statistical Parity)**

**Definition**: The proportion of candidates recommended by the AI should be similar across demographic groups.

**Formula**:
```
P(Recommended | Gender = Female) ≈ P(Recommended | Gender = Male)
```

**Target**: Ratio between 0.8 and 1.25 (80% rule from EEOC guidance)

**Why it matters**: Ensures equal opportunity to be recommended by the algorithm, preventing systematic exclusion of any group.

**Limitation**: Doesn't account for differences in actual qualification distributions (though in practice, these differences are often overstated and tied to historical discrimination).

---

#### **2. Equal Opportunity**

**Definition**: Among actually qualified candidates, the true positive rate (correctly identifying qualified candidates) should be similar across groups.

**Formula**:
```
P(Recommended | Qualified & Female) ≈ P(Recommended | Qualified & Male)
```

**Target**: Difference (Δ EOpp) < 0.05 (5 percentage points)

**Why it matters**: Ensures the algorithm is equally good at identifying qualified candidates regardless of gender. A biased system might have a much lower true positive rate for women.

**Measurement approach**: Requires defining "qualified" through objective criteria (e.g., past job performance of hired candidates, or expert ratings).

---

#### **3. False Positive Rate Parity**

**Definition**: Among unqualified candidates, the rate at which the algorithm incorrectly recommends them should be similar across groups.

**Formula**:
```
P(Recommended | Unqualified & Female) ≈ P(Recommended | Unqualified & Male)
```

**Why it matters**: Ensures the algorithm doesn't have different error patterns across groups. Some systems might "give the benefit of doubt" more readily to majority groups.

---

#### **4. Disparate Impact Ratio**

**Definition**: The ratio of positive outcome rates between protected and unprotected groups.

**Formula**:
```
Disparate Impact Ratio = P(Recommended | Female) / P(Recommended | Male)
```

**Target**: Between 0.8 and 1.25

**Why it matters**: This metric is commonly used in legal assessments of discrimination. A ratio below 0.8 suggests adverse impact against women.

---

#### **5. Calibration by Group**

**Definition**: Among candidates assigned a particular score by the algorithm, the actual success rate should be similar across demographic groups.

**Formula**: For a candidate with predicted score *s*:
```
P(Actually Successful | Score = s, Female) ≈ P(Actually Successful | Score = s, Male)
```

**Why it matters**: Ensures that AI scores mean the same thing across groups. A score of 0.85 should indicate the same likelihood of success whether the candidate is male or female.

**Measurement**: Requires tracking actual job performance of hired candidates to validate predictions.

---

#### **6. Feature Importance Parity**

**Definition**: The features contributing to predictions should be similarly important across demographic groups.

**Measurement**: Use SHAP (SHapley Additive exPlanations) or LIME (Local Interpretable Model-agnostic Explanations) to analyze feature importance separately for different demographic groups.

**Why it matters**: Reveals if the algorithm is using different criteria to evaluate different groups, even if overall accuracy appears fair.

---

#### **7. Counterfactual Fairness Test**

**Definition**: Changing only gender-related attributes in a resume should not significantly impact the recommendation.

**Measurement approach**:
1. Take real resumes and create gender-swapped versions (e.g., "President of Women's CS Society" → "President of Men's CS Society")
2. Test if the algorithm's scores change significantly
3. Calculate percentage of resumes where gender-swap changes the recommendation

**Target**: < 5% of resumes should have recommendation changes due to gender-swapping

**Why it matters**: Directly tests if the algorithm has learned to penalize gender-related information.

---

#### **8. Longitudinal Monitoring: Hiring Pipeline Conversion Rates**

**Definition**: Track conversion rates at each stage of the hiring pipeline (resume screen → interview → offer → acceptance → performance) by demographic group.

**Metrics to track**:
```
- AI Recommendation Rate by gender
- Interview invitation rate given AI recommendation, by gender  
- Offer rate given interview, by gender
- Actual job performance ratings by gender
```

**Why it matters**: Reveals if bias exists not just in AI recommendations but in subsequent human-driven stages. Also validates whether AI recommendations correlate with actual job success equally across groups.

---

#### **9. Intersectional Fairness Metrics**

**Definition**: Evaluate fairness not just for single protected attributes (gender alone, race alone) but for intersections (e.g., Black women, Asian men).

**Measurement**: Apply all above metrics to intersectional subgroups.

**Why it matters**: Bias can compound at intersections. A system might appear fair when examining gender and race separately but still disadvantage women of color.

---

### Evaluation Framework: How to Use These Metrics

**Pre-deployment Testing:**
1. Run all metrics on held-out test set before deployment
2. Set minimum acceptable thresholds for each metric
3. Require passing all fairness metrics before deployment approval

**Ongoing Monitoring:**
1. Calculate metrics monthly on actual hiring recommendations
2. Set up automated alerts for when metrics drift outside acceptable ranges
3. Conduct quarterly comprehensive fairness audits

**Continuous Improvement:**
1. When metrics indicate bias, trace back to specific algorithmic components
2. Use explainability tools to understand which features drive biased predictions
3. Iteratively refine training data, features, and model architecture
4. Re-evaluate after each change

**Stakeholder Reporting:**
1. Create transparent dashboards showing all fairness metrics
2. Report to diversity and inclusion teams, legal compliance, and executive leadership
3. Publish anonymized aggregate metrics externally to demonstrate commitment to fairness

---

### Conclusion: Case 1

Amazon's biased hiring tool illustrates how AI can perpetuate and amplify historical discrimination when trained on biased data without adequate fairness safeguards. The proposed fixes—curating balanced training data, implementing technical fairness constraints, and maintaining human oversight—address bias at multiple levels: data, algorithm, and deployment process. The comprehensive fairness metrics provide a rigorous framework for evaluating whether the tool actually achieves equitable outcomes, not just in theory but in practice. Importantly, no single metric is sufficient; a multi-metric approach is essential to capture different dimensions of fairness and ensure the tool serves all candidates justly.

---

---

## Case 2: Facial Recognition in Policing

### Background

Facial recognition technology has been increasingly deployed by law enforcement agencies worldwide for purposes including suspect identification, surveillance, and criminal investigations. However, research has consistently demonstrated that these systems exhibit significantly higher error rates for people with darker skin tones, particularly women of color. The "Gender Shades" study by Joy Buolamwini and Timnit Gebru found error rates up to 34.7% for darker-skinned women compared to less than 1% for lighter-skinned men in commercial facial recognition systems. This disparity has led to documented cases of wrongful arrests and heightened surveillance of minority communities.

---

### Task 1: Discuss Ethical Risks

The deployment of facial recognition technology in policing raises profound ethical concerns:

#### **1. Wrongful Arrests and Miscarriages of Justice**

**Risk**: Higher false positive rates for minorities mean innocent people of color are more likely to be misidentified as suspects.

**Real-world impact**:
- **Robert Williams case (2020)**: A Black man in Detroit was wrongfully arrested after facial recognition misidentified him in a shoplifting case. He was held for 30 hours before the error was acknowledged.
- **Michael Oliver case (2019)**: Another wrongful arrest in Detroit based on faulty facial recognition.
- **Nijeer Parks case (2019)**: A Black man was wrongfully accused of shoplifting and attempting to hit a police officer with a car based on facial recognition, despite being 30 miles away at the time.

**Consequences**:
- Loss of liberty and trauma from arrest and detention
- Criminal records that can affect employment and housing
- Erosion of trust in law enforcement in minority communities
- Legal costs and time burden on wrongfully accused individuals
- Potential for violence during arrests based on misidentification

**Systemic concern**: When false positives disproportionately affect minority groups, the technology effectively presumes guilt unequally across racial lines, violating fundamental principles of justice.

---

#### **2. Privacy Violations and Mass Surveillance**

**Risk**: Facial recognition enables unprecedented surveillance capabilities, particularly affecting communities already subjected to over-policing.

**Privacy concerns**:
- **Continuous tracking**: Individuals can be tracked across multiple locations through camera networks without their knowledge or consent
- **Chilling effects**: Knowledge of facial recognition surveillance may deter people from exercising rights to protest, free assembly, or accessing certain public spaces
- **Data retention**: Facial biometric data may be stored indefinitely, creating permanent surveillance records
- **Lack of consent**: Unlike other biometrics (fingerprints), facial recognition can be performed without individual knowledge or cooperation
- **Function creep**: Systems deployed for narrow purposes (e.g., identifying violent suspects) may expand to broader surveillance applications

**Disproportionate impact on minorities**:
- Minority communities often already experience higher rates of police presence and surveillance
- Facial recognition amplifies this disparity, subjecting these communities to even more intensive monitoring
- Creates discriminatory "digital stop-and-frisk" where people of color are more frequently flagged and investigated

---

#### **3. Reinforcement of Discriminatory Policing Practices**

**Risk**: Facial recognition systems trained on biased data or deployed in biased contexts perpetuate and amplify existing racial disparities in the criminal justice system.

**Feedback loop of bias**:
1. Minority communities are policed more intensively
2. This leads to more arrests and mugshot databases disproportionately containing minority faces
3. Facial recognition systems are trained on or matched against these biased databases
4. Systems then prioritize identifying people who resemble overrepresented groups
5. This leads to more stops, investigations, and arrests of minorities
6. The cycle continues, amplifying initial bias

**Algorithmic amplification**: Even small biases in the algorithm compound when combined with biased deployment decisions, human bias in interpreting results, and existing structural inequalities in policing.

---

#### **4. Erosion of Trust and Community Relations**

**Risk**: Deployment of inaccurate facial recognition technology, particularly in minority communities, damages police-community relationships.

**Consequences**:
- Reduced willingness to cooperate with law enforcement investigations
- Decreased reporting of crimes in surveilled communities
- Heightened community tensions and protests
- Perception of police as occupying force rather than public servants
- Generational trauma and fear, particularly in communities with histories of discriminatory policing

**Democratic implications**: When certain communities perceive law enforcement as using unreliable technology against them disproportionately, it undermines legitimacy of democratic institutions.

---

#### **5. Accountability Deficits**

**Risk**: The "black box" nature of many facial recognition systems, combined with proprietary technology, makes it difficult to hold anyone accountable for errors.

**Accountability challenges**:
- **Vendor opacity**: Commercial facial recognition vendors often refuse to disclose algorithmic details, citing trade secrets
- **Diffused responsibility**: When errors occur, it's unclear whether fault lies with the algorithm, the human operator, the department's deployment procedures, or the vendor
- **Lack of oversight**: Many jurisdictions deploy facial recognition without public debate, legal authorization, or regulatory frameworks
- **Inadequate remedies**: Victims of wrongful identification often have limited legal recourse

---

#### **6. Potential for Authoritarian Use and Mission Creep**

**Risk**: Technology deployed for legitimate law enforcement purposes can evolve into tools of political oppression.

**Concerns**:
- **Political surveillance**: Facial recognition at protests could identify and deter political dissidents
- **Targeting of vulnerable groups**: Could be used to identify and track immigrants, activists, or marginalized communities
- **Democratic backsliding**: If governments become more authoritarian, existing facial recognition infrastructure could be repurposed for oppression
- **International context**: Technology sold to authoritarian regimes has been used to identify and persecute ethnic minorities (e.g., Uyghurs in China)

---

### Task 2: Recommend Policies for Responsible Deployment

Given these significant ethical risks, any deployment of facial recognition in policing requires robust governance frameworks. The following policies balance the potential legitimate uses with protection of rights and prevention of harms:

#### **Policy 1: Accuracy and Performance Thresholds**

**Requirement**: Facial recognition systems must meet stringent, independently verified accuracy standards before deployment.

**Specific standards**:
- **Disaggregated accuracy testing**: Systems must be tested separately on different demographic groups (by race, gender, age, etc.) and must meet accuracy thresholds for each group independently
- **Minimum accuracy**: No more than 0.1% false positive rate for any demographic group
- **Parity requirement**: False positive rates must not vary by more than a factor of 1.5 across demographic groups
- **Regular re-certification**: Systems must be re-tested annually or whenever updated
- **Independent testing**: Accuracy testing must be conducted by independent third parties, not vendors or the deploying agency
- **Real-world conditions**: Testing must simulate actual deployment conditions (varying lighting, camera angles, image quality)

**Enforcement**:
- Public disclosure of all accuracy metrics by demographic group
- Prohibition on using systems that fail to meet standards
- Penalties for deploying uncertified systems

**Rationale**: Establishes a baseline expectation that technology must actually work reliably for all populations before risking people's liberty.

---

#### **Policy 2: Narrow Scope and Prohibited Uses**

**Requirement**: Strictly limit facial recognition use to specific, serious applications with clear legal authorization.

**Permitted uses** (examples; would require legislative authorization):
- Identifying suspects in serious violent crimes with existing photographic evidence
- Finding missing persons or endangered children
- Verifying identity of individuals already lawfully detained

**Prohibited uses**:
- **Real-time surveillance** of public spaces, protests, or assemblies
- Identification for minor offenses (traffic violations, misdemeanors)
- Immigration enforcement (due to vulnerability of affected populations)
- Identification of witnesses or victims without consent
- Pre-crime or predictive policing applications
- Any use involving minors (except missing children cases)
- Creating watchlists of protesters, activists, or political groups

**Rationale**: Limits technology to contexts where potential benefits most clearly outweigh risks, preventing mission creep.

---

#### **Policy 3: Mandatory Human Review and Verification**

**Requirement**: Facial recognition can never serve as sole basis for arrest, search, or other consequential action.

**Implementation**:
- **Human-in-the-loop**: Every facial recognition match must be reviewed by trained human officer before any action is taken
- **Independent verification**: Officers must corroborate identity through additional evidence (e.g., other witnesses, additional photos, physical description, alibi investigation)
- **Probable cause threshold**: Facial recognition match alone does not constitute probable cause for arrest; additional evidence is required
- **Documentation**: Every use of facial recognition must be logged, including the human reviewer's assessment and what additional evidence was gathered
- **Training requirements**: Officers reviewing matches must complete training on technology limitations, cognitive biases, and racial bias

**Rationale**: Prevents automation bias where humans defer to algorithmic decisions; ensures technology serves as investigative tool rather than determinative evidence.

---

#### **Policy 4: Transparency and Public Accountability**

**Requirement**: Facial recognition deployment must be transparent, publicly authorized, and subject to oversight.

**Transparency requirements**:
- **Legislative authorization**: Deployment requires explicit approval by elected representatives, not just executive/police decision
- **Public notice**: Community must be informed before deployment, with opportunity for public comment
- **Vendor disclosure**: Agencies must publicly disclose which facial recognition systems they use, including vendor, version, and known accuracy limitations
- **Usage reporting**: Quarterly public reports on:
  - Number of searches conducted
  - Hit rates and accuracy in practice
  - Demographic breakdown of searches
  - How many led to arrests, and outcomes of those cases
  - Number of wrongful identifications
- **Algorithmic transparency**: To the extent possible without compromising security, technical details of systems should be public
- **Audit trails**: Complete, tamper-proof logs of every facial recognition search

**Oversight mechanisms**:
- **Independent oversight board**: Create civilian review board with subpoena power to investigate facial recognition use
- **Regular audits**: Annual audits by independent experts examining whether policies are followed and whether disparate impacts exist
- **Legislative review**: Sunset provisions requiring re-authorization every 3-5 years

**Rationale**: Transparency enables democratic accountability and allows communities to decide whether benefits justify risks.

---

#### **Policy 5: Community Consent and Local Control**

**Requirement**: Communities, especially those most affected, should have meaningful say in whether and how facial recognition is deployed in their neighborhoods.

**Implementation**:
- **Community input**: Require public hearings in affected communities before deployment
- **Consent referenda**: In some cases, require voter approval before deployment, particularly for broad real-time surveillance
- **Disproportionate impact assessment**: Analyze and disclose how deployment will affect different neighborhoods and demographic groups
- **Community veto**: Establish mechanisms for communities to terminate facial recognition programs that prove problematic
- **Resource allocation transparency**: Disclose costs and opportunity costs (what else could resources fund)

**Special protection for over-policed communities**:
- Recognize that communities with histories of discriminatory policing should have heightened say in surveillance decisions affecting them
- Require affirmative consent from community representatives, not just lack of opposition

**Rationale**: Democratic principles demand those most affected by government surveillance have voice in authorizing it. Local control prevents top-down imposition of surveillance.

---

#### **Policy 6: Robust Data Protection and Retention Limits**

**Requirement**: Biometric data must be protected with highest security standards and retained only as long as necessary.

**Data protection requirements**:
- **Encryption**: All facial biometric data must be encrypted at rest and in transit
- **Access controls**: Strict limits on who can access facial recognition systems and databases; multi-factor authentication required
- **Audit logs**: Track every access to the system; regularly review for unauthorized use
- **Breach notification**: Immediate disclosure if biometric data is compromised
- **No commercial sharing**: Absolute prohibition on sharing facial recognition data with private companies or other governments (except under specific court orders)

**Retention limits**:
- **Probe images**: Images used to search the system should be deleted within 30 days unless part of active investigation
- **Gallery databases**: Databases matched against should include only individuals with specific legal basis (e.g., arrestees, not all driver's license photos)
- **Retention justification**: Any retention beyond minimal periods requires documented justification

**Rationale**: Biometric data is uniquely sensitive (you can't change your face); breaches or misuse carry severe privacy consequences.

---

#### **Policy 7: Legal Remedies and Wrongful Identification Protocols**

**Requirement**: Clear procedures for addressing errors and compensating victims of misidentification.

**Error correction protocols**:
- **Immediate notification**: Individuals identified by facial recognition must be informed
- **Right to challenge**: Process for individuals to contest matches and demand human review
- **Expungement**: Records of wrongful identifications must be expunged
- **Affirmative assistance**: Law enforcement must assist individuals wrongfully arrested in clearing records

**Legal remedies**:
- **Civil liability**: Create explicit right to sue for damages from wrongful arrests based on facial recognition
- **Attorney's fees**: Wronged individuals can recover legal costs
- **Statutory damages**: Minimum compensation for violations, even if specific harms are hard to quantify
- **Qualified immunity limits**: Facial recognition misuse should not be protected by qualified immunity

**Rationale**: Ensures accountability and makes victims whole; creates financial incentives for agencies to deploy technology carefully.

---

#### **Policy 8: Moratorium Pending Equity Achievement**

**Alternative policy**: Some jurisdictions have concluded facial recognition cannot be deployed equitably with current technology.

**Moratorium approach**:
- **Complete ban** on police use of facial recognition until:
  - Technology achieves equal accuracy across all demographic groups (< 0.1% variation in error rates)
  - Comprehensive regulatory framework is established
  - Independent research demonstrates more benefits than harms
  - Community consent is obtained

**Examples**:
- San Francisco, Boston, and other cities have banned police use of facial recognition
- European Union has proposed strict limitations

**Rationale**: Given documented harms and continuing inaccuracies, some argue deployment should be prohibited until technology and governance frameworks are substantially improved. The precautionary principle suggests not deploying technology that risks serious harm, even if benefits are possible.

---

### Conclusion: Case 2

Facial recognition technology in policing presents a case study in how AI systems can perpetuate and amplify societal inequalities. The higher error rates for minorities are not merely technical glitches; deployed in policing contexts, they translate directly into wrongful arrests, erosion of trust, and deepening of existing injustices. The recommended policies recognize that some applications may have legitimate public safety benefits, but these benefits can justify deployment only under stringent conditions: proven accuracy across all demographic groups, narrow scope limited to serious purposes, mandatory human verification, robust transparency and accountability mechanisms, meaningful community consent, strong data protections, and clear remedies for errors.

However, reasonable people can disagree on whether even these safeguards are sufficient. The alternative moratorium approach reflects a judgment that, given the technology's current state and the historical and ongoing harms to minority communities from over-policing, the risks outweigh benefits. Whether one advocates for carefully regulated deployment or complete prohibition, the ethical imperative is clear: facial recognition in policing must never be treated as merely a technical tool. It is a socio-technical system that intersects with fundamental rights, structural racism, and democratic governance, and must be addressed as such.

---

## Summary: Part 2

The case studies of Amazon's biased hiring tool and facial recognition in policing illustrate how AI systems can perpetuate discrimination through biased training data, flawed design choices, and deployment in contexts with pre-existing inequalities. Both cases demonstrate that technical fixes alone are insufficient; addressing algorithmic bias requires comprehensive approaches combining improved data, fairness-aware algorithms, human oversight, transparency, accountability mechanisms, and, critically, meaningful input from affected communities. The analyses provide concrete, actionable recommendations for identifying bias sources, implementing remediation strategies, and evaluating fairness through rigorous metrics. These lessons generalize beyond these specific cases to guide responsible AI development across domains.
