# Transformer-Enhanced Resume Parser  
A modular resume parser capable of handling **PDF**, **DOCX**, and **DOC** formats, enriched with **Transformer models** (BERT + Sentence Transformers) for semantic extraction and smart structuring of resume information.

This project demonstrates a full end-to-end pipeline including text extraction, cleaning, sectioning, information extraction, transformer-based semantic analysis, and final JSON assembly.

---

## 🚀 Features

### 🔹 **1. Multi-format Resume Support**
- Reads `.pdf`, `.docx`, and `.doc` resumes  
- Uses `pdfplumber`, `python-docx`, `docx2txt`

### 🔹 **2. Transformer Integration (BERT + SBERT)**
- **BERT NER** (`dslim/bert-base-NER`) for:
  - Candidate name detection  
  - Entity hints (skills, organizations)

- **SentenceTransformer** (`all-MiniLM-L6-v2`) for:
  - Semantic skill detection  
  - Bullet-point embeddings  
  - KMeans clustering of experience sections  
  - ML-powered structural understanding

### 🔹 **3. Information Extracted**
- **Contact Info**: Name, email, phone  
- **Education**: Degree, institution, year (best-effort extraction)  
- **Work Experience**: Company, title, duration, bullet points, description  
- **Skills**: Combined rule-based + ML semantic detection  
- **Projects & Certifications**  
- **Community Service**  
- **ML Metadata**: Clusters, transformer-detected name, transformer-detected skills

### 🔹 **4. Clean JSON Output**
Final output stored as `output.json`, ready for downstream processing.

---

## 🏃‍♂️ How to Run the Parser

### Clone the repo
```bash
git clone <REPO_URL>
cd resume_parser

pip install -r requirements.txt

python run.py "path/to/resume.pdf"

### Output
- Extracted structured JSON → `output.json`
- Additional intermediate files:
  - `parsed_output.txt`
  - `cleaned_output.txt`
  - `sections.json`
  - `final_struct*.json`

---

## 🧠 Transformer Models Used

### **1. BERT (dslim/bert-base-NER)**
Used for:
- Candidate name detection  
- Primary NER extraction  

### **2. SentenceTransformer (all-MiniLM-L6-v2)**
Used for:
- Skill extraction (semantic similarity)  
- Experience bullet embeddings  
- KMeans clustering  

---

## 📌 Notes
- No fine-tuning required — all models are pre-trained.
- Fully modular — swap in/out components easily.
- Designed to handle inconsistent real-world resumes.
- Outputs human-friendly JSON for integration with ATS or downstream ML systems.

---

## 📬 Contact
**Hitesh Garg**  
Email: garghitesh998@gmail.com  
Phones: +919310666184