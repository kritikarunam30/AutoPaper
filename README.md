# AutoPaper

AutoPaper is an AI-powered, agentic multi-agent research automation system that transforms unstructured research artifacts into fully formatted, publication-ready LaTeX research papers.

It autonomously processes notes, PDFs, DOCX files, markdown, CSV datasets, and images — then coordinates specialized agents to generate structured academic content, detect research gaps, assess plagiarism risk, score quality, and synthesize a complete LaTeX project with PDF output.

---

## 🚀 What AutoPaper Does

AutoPaper implements a **hub-and-spoke multi-agent architecture** with an Orchestrator coordinating specialized agents through iterative refinement cycles.

---

### Specification Files

- **Requirements Document**  
  `.kiro\specs\autopaper\requirements.md` 

- **Design Document**  
  `.kiro\specs\autopaper\design.md`  
  Contains full architecture, agent interfaces, data models, execution flow, and testing strategy.



### Core Capabilities

- 📂 Multi-format file ingestion (PDF, DOCX, MD, CSV, Images)
- 🧠 Document structure detection (Title, Abstract, Introduction, etc.)
- ✍️ Scientific writing enhancement (informal → academic prose)
- 📊 Dataset interpretation & LaTeX figure generation
- 📚 Citation normalization (IEEE, ACM, Springer)
- 🔍 Research gap detection & positioning analysis
- 🛡️ Plagiarism risk estimation
- 📈 Multi-dimensional quality scoring
- 🔁 Automatic refinement cycles until threshold met
- 📄 Complete LaTeX project generation (Overleaf-compatible)
- 🖥️ Web-based dashboard with real-time agent execution logs

---

## 🧩 Multi-Agent Architecture

AutoPaper consists of:

- **Orchestrator Agent** – Coordinates all agents and manages refinement cycles  
- **Input Processing Agent** – Extracts and normalizes text  
- **Document Understanding Agent** – Detects structure and missing sections  
- **Scientific Writing Agent** – Converts informal notes into academic prose  
- **Data & Figure Agent** – Interprets datasets and generates LaTeX figures  
- **Citation Agent** – Formats citations and generates BibTeX  
- **Research Gap Detection Agent** – Identifies missing comparative analysis  
- **Plagiarism Risk Agent** – Detects repetition and similarity risk  
- **Quality & Compliance Agent** – Scores document across 8 quality dimensions  
- **LaTeX Synthesis Agent** – Produces final LaTeX + PDF output  

