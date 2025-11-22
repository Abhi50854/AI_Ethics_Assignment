# Part 1: Theoretical Understanding (30%)

## 1. Short Answer Questions

### Q1: Define algorithmic bias and provide two examples of how it manifests in AI systems.

**Algorithmic bias** refers to systematic and repeatable errors in computer systems that create unfair outcomes, typically favoring certain groups over others. It occurs when AI systems produce results that are systematically prejudiced due to flawed assumptions in the machine learning process, unrepresentative training data, or biased human decisions during development.

**Example 1: Facial Recognition Systems**

Facial recognition technology has demonstrated significant racial and gender bias. Studies have shown that these systems have higher error rates for people with darker skin tones, particularly women of color. For instance, research by Joy Buolamwini and Timnit Gebru found that commercial facial recognition systems had error rates of up to 34.7% for darker-skinned women compared to less than 1% for lighter-skinned men. This bias stems from training datasets that predominantly feature lighter-skinned individuals, leading to poor performance on underrepresented groups. The consequences are severe in applications like law enforcement, where misidentification can lead to wrongful arrests.

**Example 2: Credit Scoring and Lending Algorithms**

Financial institutions use AI algorithms to assess creditworthiness and make lending decisions. However, these systems have shown bias against minority communities. Even when explicitly excluding race as a variable, algorithms can use proxy variables (like zip code, education level, or employment history) that correlate with race, perpetuating historical discrimination. For example, if an algorithm is trained on historical lending data where minority communities were previously denied loans at higher rates, it may learn to replicate these discriminatory patterns, denying fair access to credit for qualified applicants from these communities.

---

### Q2: Explain the difference between transparency and explainability in AI. Why are both important?

**Transparency** and **explainability** are related but distinct concepts in AI ethics:

**Transparency** refers to the openness and accessibility of information about an AI system's design, development process, data sources, and operational mechanisms. It answers the question: *"How was this system built?"* Transparency includes:
- Disclosing what data was used for training
- Documenting the model architecture and algorithms
- Revealing who developed the system and their funding sources
- Sharing performance metrics and limitations
- Publishing source code (when appropriate)

**Explainability** (or interpretability) refers to the ability to understand and articulate how an AI system arrives at specific decisions or predictions. It answers the question: *"Why did the system make this particular decision?"* Explainability includes:
- Providing human-understandable reasons for individual predictions
- Identifying which features or inputs most influenced a decision
- Offering counterfactual explanations (e.g., "If X had been different, the outcome would have changed")
- Using interpretable models or post-hoc explanation methods

**Why Both Are Important:**

1. **Transparency enables accountability**: Without knowing how a system was built, stakeholders cannot assess whether appropriate ethical safeguards were implemented or whether the system is fit for its intended purpose.

2. **Explainability enables trust and recourse**: When AI makes decisions affecting people's lives (healthcare diagnoses, loan approvals, criminal sentencing), individuals have a right to understand why those decisions were made. This enables them to challenge unfair decisions and builds trust in the system.

3. **Together, they enable improvement**: Transparency helps identify systemic issues in design and data, while explainability helps identify problematic patterns in specific decisions. Both are necessary for debugging, auditing, and improving AI systems.

4. **Legal and regulatory compliance**: Regulations like GDPR mandate both transparency (through documentation requirements) and explainability (through the "right to explanation" for automated decisions).

5. **Different audiences need different information**: Transparency serves developers, auditors, and policymakers who need to understand the system architecture, while explainability serves end-users who need to understand individual decisions affecting them.

---

### Q3: How does GDPR (General Data Protection Regulation) impact AI development in the EU?

The **General Data Protection Regulation (GDPR)**, which came into effect in May 2018, has profound implications for AI development in the European Union. It establishes strict requirements for data protection and privacy that directly affect how AI systems are built, deployed, and maintained.

**Key Impacts on AI Development:**

**1. Data Minimization and Purpose Limitation**
- GDPR requires that only necessary data be collected for specific, legitimate purposes (Article 5)
- AI developers cannot collect massive datasets indiscriminately; they must justify each data point's necessity
- This challenges data-hungry AI approaches and encourages more efficient, privacy-preserving machine learning techniques

**2. Right to Explanation (Article 22)**
- Individuals have the right not to be subject to decisions based solely on automated processing that significantly affects them, unless they give explicit consent
- When automated decision-making is used, individuals have the right to obtain meaningful information about the logic involved
- This mandates explainable AI approaches, particularly for high-stakes applications like credit scoring, hiring, or insurance

**3. Consent Requirements (Articles 6-7)**
- AI systems processing personal data must have a lawful basis, often requiring explicit, informed, and freely given consent
- Consent must be specific to each purpose, making it challenging to repurpose data for new AI applications
- Pre-checked boxes or bundled consent are not acceptable

**4. Data Subject Rights**
- **Right to access**: Individuals can request information about how their data is being used in AI systems
- **Right to rectification**: Individuals can correct inaccurate data that may bias AI predictions
- **Right to erasure ("right to be forgotten")**: Individuals can request deletion of their data, requiring AI systems to be retrained or adjusted
- **Right to data portability**: Individuals can obtain their data in machine-readable format, enabling competition and user control

**5. Privacy by Design and Default (Article 25)**
- AI systems must incorporate data protection measures from the earliest design stages
- Default settings must be the most privacy-protective
- This encourages techniques like federated learning, differential privacy, and on-device processing

**6. Data Protection Impact Assessments (Article 35)**
- High-risk AI applications (e.g., large-scale profiling, automated decision-making) require formal assessments of privacy risks before deployment
- Organizations must document potential impacts and mitigation measures

**7. Cross-Border Data Transfers**
- AI systems using cloud infrastructure or global datasets must comply with restrictions on transferring personal data outside the EU
- This complicates using international AI services or training on global datasets

**8. Accountability and Documentation**
- Organizations must maintain records of processing activities, including AI model training and deployment
- They must demonstrate compliance through documentation, not just assert it

**Practical Implications for AI Developers:**

- **Increased development costs**: Compliance requires legal expertise, privacy-enhancing technologies, and careful documentation
- **Innovation in privacy-preserving AI**: GDPR has spurred development of techniques like federated learning, differential privacy, and synthetic data generation
- **Competitive advantage**: Organizations with robust GDPR-compliant AI can more easily expand across EU markets
- **Global influence**: GDPR has become a de facto global standard, with many organizations applying GDPR principles worldwide
- **Penalties for non-compliance**: Fines up to €20 million or 4% of global annual revenue incentivize serious compliance efforts

In summary, GDPR fundamentally shapes AI development in the EU by prioritizing individual privacy rights, mandating explainability, and requiring privacy-by-design approaches. While it creates compliance challenges, it also drives innovation in ethical, privacy-preserving AI technologies.

---

## 2. Ethical Principles Matching

Match the following principles to their definitions:

**Principles:**
- A) Justice
- B) Non-maleficence
- C) Autonomy
- D) Sustainability

**Definitions:**
1. Ensuring AI does not harm individuals or society
2. Respecting users' right to control their data and decisions
3. Designing AI to be environmentally friendly
4. Fair distribution of AI benefits and risks

**Answers:**

| Principle | Definition | Match |
|-----------|------------|-------|
| **A) Justice** | Fair distribution of AI benefits and risks | **4** |
| **B) Non-maleficence** | Ensuring AI does not harm individuals or society | **1** |
| **C) Autonomy** | Respecting users' right to control their data and decisions | **2** |
| **D) Sustainability** | Designing AI to be environmentally friendly | **3** |

**Detailed Explanations:**

**A) Justice (Definition 4)**: The principle of justice in AI ethics concerns fairness and equitable distribution of both the benefits and burdens of AI systems. This includes ensuring that AI advantages are accessible to all segments of society, not just privileged groups, and that the risks and negative consequences are not disproportionately borne by vulnerable populations. Justice demands that AI systems do not perpetuate or exacerbate existing social inequalities.

**B) Non-maleficence (Definition 1)**: Derived from medical ethics ("first, do no harm"), non-maleficence requires that AI systems should not cause harm to individuals or society. This includes preventing physical harm, psychological distress, economic disadvantage, and social injustice. Developers must proactively identify potential harms and implement safeguards, including rigorous testing, safety mechanisms, and ongoing monitoring.

**C) Autonomy (Definition 2)**: Autonomy recognizes individuals' right to self-determination and control over their own lives. In AI contexts, this means respecting users' ability to make informed decisions about their data, understand and contest automated decisions affecting them, and maintain meaningful human agency rather than being subject to opaque algorithmic control. Autonomy is closely related to concepts of informed consent and user empowerment.

**D) Sustainability (Definition 3)**: Sustainability in AI ethics addresses the environmental impact of AI systems, particularly their significant energy consumption and carbon footprint. Training large AI models can consume enormous amounts of electricity and generate substantial greenhouse gas emissions. Sustainable AI practices include optimizing computational efficiency, using renewable energy, considering the full lifecycle environmental impact of AI hardware, and ensuring that AI applications contribute to rather than detract from environmental goals.

---

## Summary

Part 1 demonstrates understanding of:
- **Algorithmic bias**: Its definition and real-world manifestations in facial recognition and lending
- **Transparency vs. Explainability**: Distinct concepts addressing different aspects of AI accountability
- **GDPR's impact**: Comprehensive influence on AI development through privacy requirements and user rights
- **Ethical principles**: Core frameworks guiding responsible AI development (justice, non-maleficence, autonomy, sustainability)

These theoretical foundations are essential for analyzing case studies and conducting practical bias audits in subsequent sections of this assignment.
