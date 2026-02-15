# Design Document: AutoPaper

## Overview

AutoPaper is a multi-agent AI system that transforms unstructured research artifacts into publication-ready LaTeX papers. The architecture follows a hub-and-spoke pattern with a central Orchestrator coordinating 9 specialized agents. The system implements an iterative refinement workflow where agents collaborate through shared state and mutual critique to produce high-quality academic papers.

The system is built as a full-stack web application with a Python Flask backend hosting the multi-agent framework and a React frontend providing an intuitive step-based interface. The design emphasizes modularity, extensibility, and autonomous operation with minimal user intervention.

## Architecture

### High-Level Architecture

```mermaid
graph TB
    UI[React Frontend]
    API[Flask REST API]
    ORCH[Orchestrator Agent]
    
    INPUT[Input Processing Agent]
    DOC[Document Understanding Agent]
    WRITE[Scientific Writing Agent]
    DATA[Data & Figure Agent]
    CITE[Citation & Reference Agent]
    GAP[Research Gap Detection Agent]
    PLAG[Plagiarism Risk Agent]
    QUAL[Quality & Compliance Agent]
    LATEX[LaTeX Synthesis Agent]
    
    STATE[(Shared State Store)]
    LLM[LLM API]
    
    UI <-->|HTTP/WebSocket| API
    API --> ORCH
    ORCH <--> STATE
    
    ORCH --> INPUT
    ORCH --> DOC
    ORCH --> WRITE
    ORCH --> DATA
    ORCH --> CITE
    ORCH --> GAP
    ORCH --> PLAG
    ORCH --> QUAL
    ORCH --> LATEX
    
    INPUT <--> STATE
    DOC <--> STATE
    WRITE <--> STATE
    DATA <--> STATE
    CITE <--> STATE
    GAP <--> STATE
    PLAG <--> STATE
    QUAL <--> STATE
    LATEX <--> STATE
    
    WRITE --> LLM
    GAP --> LLM
    PLAG --> LLM
```

### Agent Execution Flow

```mermaid
sequenceDiagram
    participant User
    participant Orchestrator
    participant Input
    participant Doc
    participant Write
    participant Gap
    participant Plag
    participant Quality
    participant LaTeX
    participant State
    
    User->>Orchestrator: Upload files + Select template
    Orchestrator->>Input: Extract text from files
    Input->>State: Store normalized text
    
    Orchestrator->>Doc: Analyze structure
    Doc->>State: Store section map
    
    Orchestrator->>Write: Generate academic prose
    Write->>State: Store enhanced content
    
    Orchestrator->>Gap: Detect research gaps
    Gap->>State: Store gap analysis
    
    Orchestrator->>Plag: Estimate plagiarism risk
    Plag->>State: Store risk score
    
    Orchestrator->>Quality: Score all metrics
    Quality->>State: Store quality scores
    
    alt Quality below threshold
        Orchestrator->>Write: Refine content
        Write->>State: Update content
        Orchestrator->>Quality: Re-score
    end
    
    Orchestrator->>LaTeX: Generate final output
    LaTeX->>State: Store LaTeX files
    LaTeX->>User: Return PDF + source
```

### Refinement Cycle Flow

```mermaid
stateDiagram-v2
    [*] --> Initial_Generation
    Initial_Generation --> Gap_Detection
    Gap_Detection --> Plagiarism_Check
    Plagiarism_Check --> Quality_Scoring
    
    Quality_Scoring --> Check_Thresholds
    Check_Thresholds --> Refinement : Scores below threshold
    Check_Thresholds --> Final_Synthesis : All thresholds met
    
    Refinement --> Gap_Detection : Cycle < Max
    Refinement --> Final_Synthesis : Cycle >= Max
    
    Final_Synthesis --> [*]
```

## Components and Interfaces

### 1. Orchestrator Agent

**Responsibility:** Central coordinator managing task decomposition, agent execution order, shared state, and refinement cycles.

**Interface:**
```python
class OrchestratorAgent:
    def __init__(self, shared_state: SharedState, config: Config):
        self.state = shared_state
        self.config = config
        self.agents = self._initialize_agents()
        self.max_refinement_cycles = config.max_refinement_cycles
        
    def execute_pipeline(self, user_request: UserRequest) -> PipelineResult:
        """
        Main execution method that coordinates all agents.
        Returns final LaTeX output and metadata.
        """
        pass
        
    def decompose_task(self, request: UserRequest) -> List[AgentTask]:
        """
        Breaks down paper generation into subtasks.
        Returns ordered list of tasks with dependencies.
        """
        pass
        
    def should_refine(self, quality_scores: QualityScores) -> bool:
        """
        Determines if refinement cycle is needed based on quality thresholds.
        """
        pass
        
    def trigger_refinement(self, feedback: QualityFeedback) -> None:
        """
        Initiates refinement cycle with specific agents based on feedback.
        """
        pass
```

**Key Algorithms:**
- Task dependency resolution using topological sort
- Refinement cycle management with exponential backoff
- Quality threshold evaluation across multiple dimensions

### 2. Input Processing Agent

**Responsibility:** Extract and normalize text from multiple file formats.

**Interface:**
```python
class InputProcessingAgent:
    def __init__(self, shared_state: SharedState):
        self.state = shared_state
        self.extractors = {
            'pdf': PDFExtractor(),
            'docx': DOCXExtractor(),
            'md': MarkdownExtractor(),
            'csv': CSVExtractor(),
            'image': OCRExtractor()
        }
        
    def process_files(self, files: List[UploadedFile]) -> ProcessingResult:
        """
        Extracts text from all uploaded files and consolidates.
        Returns normalized text with metadata.
        """
        pass
        
    def extract_text(self, file: UploadedFile) -> ExtractedText:
        """
        Routes file to appropriate extractor based on format.
        """
        pass
        
    def detect_citations(self, text: str) -> List[Citation]:
        """
        Identifies inline citations using regex patterns.
        """
        pass
        
    def normalize_text(self, raw_texts: List[str]) -> str:
        """
        Consolidates and cleans extracted text.
        """
        pass
```

**Dependencies:**
- PyMuPDF for PDF extraction
- python-docx for DOCX extraction
- Tesseract OCR for image text extraction
- Pandas for CSV parsing

### 3. Document Understanding Agent

**Responsibility:** Analyze document structure and identify sections.

**Interface:**
```python
class DocumentUnderstandingAgent:
    def __init__(self, shared_state: SharedState):
        self.state = shared_state
        self.section_patterns = self._load_section_patterns()
        
    def analyze_structure(self, text: str) -> DocumentStructure:
        """
        Detects sections and returns structured representation.
        """
        pass
        
    def detect_sections(self, text: str) -> List[Section]:
        """
        Identifies section boundaries using heuristics and patterns.
        """
        pass
        
    def identify_missing_sections(self, detected: List[Section]) -> List[str]:
        """
        Compares detected sections against required sections.
        """
        pass
        
    def suggest_restructuring(self, structure: DocumentStructure) -> List[Suggestion]:
        """
        Recommends structural improvements.
        """
        pass
```

**Section Detection Strategy:**
- Pattern matching for common section headers (case-insensitive)
- Heading level analysis (markdown #, LaTeX \section)
- Content-based classification using keyword matching
- Confidence scoring for ambiguous boundaries

### 4. Scientific Writing Agent

**Responsibility:** Convert informal notes to formal academic prose and generate missing content.

**Interface:**
```python
class ScientificWritingAgent:
    def __init__(self, shared_state: SharedState, llm_client: LLMClient):
        self.state = shared_state
        self.llm = llm_client
        
    def enhance_prose(self, text: str, section_type: str) -> str:
        """
        Converts informal text to formal academic writing.
        """
        pass
        
    def expand_ideas(self, incomplete_text: str, context: str) -> str:
        """
        Expands incomplete ideas with academic context.
        """
        pass
        
    def generate_section(self, section_type: str, context: Dict) -> str:
        """
        Generates missing section content from available context.
        """
        pass
        
    def generate_keywords(self, document: str) -> List[str]:
        """
        Extracts relevant keywords from document content.
        """
        pass
        
    def refine_content(self, text: str, feedback: str) -> str:
        """
        Improves content based on quality feedback.
        """
        pass
```

**LLM Prompting Strategy:**
- Section-specific system prompts (Introduction vs Methodology)
- Few-shot examples of informal → formal transformations
- Domain terminology preservation through context injection
- Temperature tuning (lower for factual sections, higher for discussion)

### 5. Data & Figure Agent

**Responsibility:** Process datasets and generate figure descriptions.

**Interface:**
```python
class DataFigureAgent:
    def __init__(self, shared_state: SharedState):
        self.state = shared_state
        self.figure_counter = 0
        self.table_counter = 0
        
    def interpret_dataset(self, csv_data: pd.DataFrame) -> DataInterpretation:
        """
        Analyzes dataset and generates statistical explanations.
        """
        pass
        
    def generate_caption(self, figure_ref: str, context: str) -> str:
        """
        Creates descriptive caption for figure.
        """
        pass
        
    def create_figure_environment(self, figure: Figure) -> str:
        """
        Generates LaTeX figure environment with proper syntax.
        """
        pass
        
    def auto_number_elements(self, document: str) -> str:
        """
        Assigns sequential numbers to figures and tables.
        """
        pass
        
    def validate_placement(self, latex: str) -> List[PlacementIssue]:
        """
        Checks figure placement according to LaTeX best practices.
        """
        pass
```

**Figure Environment Template:**
```latex
\begin{figure}[htbp]
    \centering
    \includegraphics[width=0.8\columnwidth]{figures/figure_name.pdf}
    \caption{Generated caption text}
    \label{fig:figure_label}
\end{figure}
```

### 6. Citation & Reference Agent

**Responsibility:** Manage citations and generate BibTeX entries.

**Interface:**
```python
class CitationReferenceAgent:
    def __init__(self, shared_state: SharedState, citation_format: str):
        self.state = shared_state
        self.format = citation_format  # 'ieee', 'acm', 'springer'
        self.bibtex_entries = {}
        
    def convert_citations(self, text: str) -> str:
        """
        Converts inline citations to selected format.
        """
        pass
        
    def generate_bibtex(self, citations: List[Citation]) -> Dict[str, str]:
        """
        Creates BibTeX entries for all citations.
        """
        pass
        
    def fetch_metadata(self, doi: str) -> BibTeXEntry:
        """
        Retrieves citation metadata from DOI using CrossRef API.
        """
        pass
        
    def remove_duplicates(self, entries: List[BibTeXEntry]) -> List[BibTeXEntry]:
        """
        Deduplicates citations based on DOI and title similarity.
        """
        pass
        
    def check_consistency(self, document: str, bibliography: Dict) -> ConsistencyReport:
        """
        Validates that all inline citations have bibliography entries and vice versa.
        """
        pass
```

**Citation Format Mapping:**
- IEEE: `[1]`, `[2]`, `[3-5]`
- ACM: `[Author Year]`, `[Author1 and Author2 Year]`
- Springer: `[1, 2, 3]` or `(Author Year)`

### 7. Research Gap Detection Agent

**Responsibility:** Identify research gaps and suggest improvements.

**Interface:**
```python
class GapDetectionAgent:
    def __init__(self, shared_state: SharedState, llm_client: LLMClient):
        self.state = shared_state
        self.llm = llm_client
        
    def analyze_gaps(self, introduction: str, related_work: str) -> GapAnalysis:
        """
        Identifies research gaps in Introduction and Related Work sections.
        """
        pass
        
    def detect_missing_comparisons(self, related_work: str) -> List[Comparison]:
        """
        Finds missing comparative discussions.
        """
        pass
        
    def check_recent_citations(self, citations: List[Citation]) -> CitationAnalysis:
        """
        Analyzes citation recency (flags if < 20% from last 3 years).
        """
        pass
        
    def identify_underexplored_dimensions(self, content: str) -> List[Dimension]:
        """
        Detects research dimensions not adequately addressed.
        """
        pass
        
    def generate_gap_justification(self, gaps: List[Gap]) -> str:
        """
        Creates paragraph explaining research gap and contribution.
        """
        pass
        
    def calculate_gap_score(self, analysis: GapAnalysis) -> float:
        """
        Computes overall gap clarity score (0-100).
        """
        pass
```

**Gap Detection Heuristics:**
- Comparative analysis: Check for "compared to", "unlike", "in contrast to"
- Citation recency: Parse years from citations, calculate distribution
- Dimension coverage: Use LLM to identify research dimensions (scalability, security, usability, etc.)
- Contribution clarity: Check for explicit "our contribution" or "we propose" statements

### 8. Plagiarism Risk Estimation Agent

**Responsibility:** Detect potential plagiarism issues and suggest rephrasing.

**Interface:**
```python
class PlagiarismRiskAgent:
    def __init__(self, shared_state: SharedState, llm_client: LLMClient):
        self.state = shared_state
        self.llm = llm_client
        self.embedding_model = SentenceTransformer('all-MiniLM-L6-v2')
        
    def estimate_risk(self, document: str) -> PlagiarismReport:
        """
        Calculates overall plagiarism risk score and identifies issues.
        """
        pass
        
    def detect_self_repetition(self, document: str) -> List[Repetition]:
        """
        Finds repeated phrases across sections using n-gram analysis.
        """
        pass
        
    def identify_generic_templates(self, text: str) -> List[TemplateMatch]:
        """
        Matches against database of common academic template phrases.
        """
        pass
        
    def semantic_similarity_scan(self, sentences: List[str]) -> List[SimilarityMatch]:
        """
        Computes sentence embeddings and finds high-similarity pairs.
        """
        pass
        
    def flag_high_risk_phrases(self, text: str) -> List[RiskPhrase]:
        """
        Identifies phrases likely to trigger plagiarism detectors.
        """
        pass
        
    def suggest_rephrasing(self, risky_text: str) -> List[Alternative]:
        """
        Generates alternative phrasings using LLM.
        """
        pass
```

**Risk Scoring Formula:**
```
plagiarism_risk = (
    0.3 * self_repetition_score +
    0.2 * generic_template_score +
    0.4 * semantic_similarity_score +
    0.1 * high_risk_phrase_score
)
```

**Thresholds:**
- Low risk: 0-30
- Medium risk: 31-60
- High risk: 61-100

### 9. Quality & Compliance Agent

**Responsibility:** Score document quality across multiple dimensions and trigger refinement.

**Interface:**
```python
class QualityComplianceAgent:
    def __init__(self, shared_state: SharedState, thresholds: QualityThresholds):
        self.state = shared_state
        self.thresholds = thresholds
        
    def score_document(self, document: DocumentState) -> QualityScores:
        """
        Evaluates all quality dimensions and returns scores.
        """
        pass
        
    def score_structural_completeness(self, structure: DocumentStructure) -> float:
        """
        Scores based on presence of required sections (0-100).
        """
        pass
        
    def score_academic_tone(self, text: str) -> float:
        """
        Evaluates formality and academic style (0-100).
        """
        pass
        
    def score_coherence(self, document: str) -> float:
        """
        Assesses logical flow between sections (0-100).
        """
        pass
        
    def score_citation_consistency(self, consistency_report: ConsistencyReport) -> float:
        """
        Scores citation quality (0-100).
        """
        pass
        
    def validate_latex_syntax(self, latex: str) -> SyntaxValidation:
        """
        Checks LaTeX for syntax errors using lacheck or similar.
        """
        pass
        
    def check_template_compliance(self, latex: str, template: str) -> ComplianceReport:
        """
        Validates adherence to template requirements.
        """
        pass
        
    def generate_feedback(self, scores: QualityScores) -> QualityFeedback:
        """
        Creates actionable feedback for low-scoring dimensions.
        """
        pass
```

**Quality Dimensions:**
1. Structural Completeness: (present_sections / required_sections) * 100
2. Academic Tone: LLM-based scoring with formality rubric
3. Coherence: Sentence embedding cosine similarity between adjacent sections
4. Citation Consistency: (valid_citations / total_citations) * 100
5. Research Gap Clarity: From Gap Detection Agent
6. Plagiarism Risk: 100 - plagiarism_risk_score
7. LaTeX Syntax: Binary (pass/fail) converted to 100/0
8. Template Compliance: Percentage of template requirements met

**Default Thresholds:**
- All dimensions: >= 70 to pass
- Critical dimensions (syntax, compliance): >= 90 to pass

### 10. LaTeX Synthesis Agent

**Responsibility:** Generate final LaTeX project with all components.

**Interface:**
```python
class LaTeXSynthesisAgent:
    def __init__(self, shared_state: SharedState, template: str):
        self.state = shared_state
        self.template = template
        self.template_loader = TemplateLoader()
        
    def generate_project(self) -> LaTeXProject:
        """
        Creates complete LaTeX project structure.
        """
        pass
        
    def apply_template(self, content: DocumentContent) -> str:
        """
        Applies selected template to structured content.
        """
        pass
        
    def generate_main_tex(self, sections: Dict[str, str]) -> str:
        """
        Creates main.tex with all sections in correct order.
        """
        pass
        
    def generate_references_bib(self, bibtex_entries: Dict) -> str:
        """
        Creates references.bib file.
        """
        pass
        
    def organize_figures(self, figures: List[Figure]) -> FigureFolder:
        """
        Creates figures folder structure and copies files.
        """
        pass
        
    def validate_compilation(self, latex_project: LaTeXProject) -> CompilationResult:
        """
        Attempts to compile LaTeX and reports errors.
        """
        pass
        
    def generate_pdf(self, latex_project: LaTeXProject) -> bytes:
        """
        Compiles LaTeX to PDF using pdflatex.
        """
        pass
```

**Template Structure:**
```
project/
├── main.tex
├── references.bib
├── figures/
│   ├── figure1.pdf
│   ├── figure2.png
│   └── ...
└── template_files/
    ├── IEEEtran.cls (if IEEE)
    ├── acmart.cls (if ACM)
    └── ...
```

**Main.tex Template (IEEE Example):**
```latex
\documentclass[conference]{IEEEtran}
\usepackage{graphicx}
\usepackage{cite}

\begin{document}

\title{{{TITLE}}}
\author{{{AUTHORS}}}
\maketitle

\begin{abstract}
{{ABSTRACT}}
\end{abstract}

\begin{IEEEkeywords}
{{KEYWORDS}}
\end{IEEEkeywords}

\section{Introduction}
{{INTRODUCTION}}

\section{Related Work}
{{RELATED_WORK}}

\section{Methodology}
{{METHODOLOGY}}

\section{Results}
{{RESULTS}}

\section{Discussion}
{{DISCUSSION}}

\section{Conclusion}
{{CONCLUSION}}

\bibliographystyle{IEEEtran}
\bibliography{references}

\end{document}
```

## Data Models

### Shared State Schema

```python
@dataclass
class SharedState:
    """Central state accessible to all agents."""
    
    # Input data
    uploaded_files: List[UploadedFile]
    normalized_text: str
    detected_citations: List[Citation]
    
    # Document structure
    document_structure: DocumentStructure
    sections: Dict[str, str]  # section_name -> content
    missing_sections: List[str]
    
    # Enhanced content
    enhanced_sections: Dict[str, str]
    generated_keywords: List[str]
    
    # Data and figures
    datasets: List[pd.DataFrame]
    figures: List[Figure]
    tables: List[Table]
    
    # Citations
    bibtex_entries: Dict[str, BibTeXEntry]
    citation_format: str
    
    # Analysis results
    gap_analysis: GapAnalysis
    plagiarism_report: PlagiarismReport
    quality_scores: QualityScores
    
    # LaTeX output
    latex_project: LaTeXProject
    pdf_output: bytes
    
    # Metadata
    selected_template: str
    refinement_cycle_count: int
    execution_log: List[LogEntry]
```

### Document Structure

```python
@dataclass
class DocumentStructure:
    """Represents detected document structure."""
    sections: List[Section]
    confidence_score: float
    suggested_restructuring: List[Suggestion]

@dataclass
class Section:
    """Individual section in document."""
    name: str  # 'Introduction', 'Methodology', etc.
    content: str
    start_index: int
    end_index: int
    confidence: float
    subsections: List['Section']
```

### Quality Scores

```python
@dataclass
class QualityScores:
    """Quality metrics across all dimensions."""
    structural_completeness: float  # 0-100
    academic_tone: float  # 0-100
    coherence: float  # 0-100
    citation_consistency: float  # 0-100
    research_gap_clarity: float  # 0-100
    plagiarism_risk_inverse: float  # 0-100 (100 - risk)
    latex_syntax: float  # 0 or 100
    template_compliance: float  # 0-100
    
    def overall_score(self) -> float:
        """Weighted average of all dimensions."""
        return (
            self.structural_completeness * 0.15 +
            self.academic_tone * 0.15 +
            self.coherence * 0.15 +
            self.citation_consistency * 0.10 +
            self.research_gap_clarity * 0.15 +
            self.plagiarism_risk_inverse * 0.15 +
            self.latex_syntax * 0.10 +
            self.template_compliance * 0.05
        )
    
    def below_threshold(self, thresholds: QualityThresholds) -> List[str]:
        """Returns list of dimensions below threshold."""
        issues = []
        if self.structural_completeness < thresholds.structural: issues.append('structural_completeness')
        if self.academic_tone < thresholds.tone: issues.append('academic_tone')
        if self.coherence < thresholds.coherence: issues.append('coherence')
        if self.citation_consistency < thresholds.citation: issues.append('citation_consistency')
        if self.research_gap_clarity < thresholds.gap: issues.append('research_gap_clarity')
        if self.plagiarism_risk_inverse < thresholds.plagiarism: issues.append('plagiarism_risk')
        if self.latex_syntax < thresholds.syntax: issues.append('latex_syntax')
        if self.template_compliance < thresholds.compliance: issues.append('template_compliance')
        return issues
```

### Gap Analysis

```python
@dataclass
class GapAnalysis:
    """Research gap detection results."""
    missing_comparisons: List[Comparison]
    citation_recency_score: float  # % of citations from last 3 years
    underexplored_dimensions: List[Dimension]
    gap_justification_paragraph: str
    gap_clarity_score: float  # 0-100
    suggestions: List[Suggestion]

@dataclass
class Comparison:
    """Missing comparative discussion."""
    related_work: str
    missing_comparison_with: str
    suggested_text: str

@dataclass
class Dimension:
    """Research dimension."""
    name: str  # 'scalability', 'security', 'usability', etc.
    coverage_score: float  # 0-100
    suggested_additions: str
```

### Plagiarism Report

```python
@dataclass
class PlagiarismReport:
    """Plagiarism risk assessment."""
    overall_risk_score: float  # 0-100
    self_repetitions: List[Repetition]
    generic_templates: List[TemplateMatch]
    semantic_similarities: List[SimilarityMatch]
    high_risk_phrases: List[RiskPhrase]
    rephrasing_suggestions: Dict[str, List[str]]  # original -> alternatives

@dataclass
class Repetition:
    """Self-repetition instance."""
    text: str
    occurrences: List[Location]
    severity: str  # 'low', 'medium', 'high'

@dataclass
class Location:
    """Text location."""
    section: str
    start_index: int
    end_index: int
```

### LaTeX Project

```python
@dataclass
class LaTeXProject:
    """Complete LaTeX project structure."""
    main_tex: str
    references_bib: str
    figures_folder: Dict[str, bytes]  # filename -> file_content
    template_files: Dict[str, str]  # filename -> file_content
    compilation_log: str
    pdf_output: bytes
```

### Agent Communication Messages

```python
@dataclass
class AgentTask:
    """Task assigned to an agent."""
    agent_name: str
    task_type: str
    input_data: Dict[str, Any]
    dependencies: List[str]  # task IDs that must complete first
    priority: int

@dataclass
class AgentResult:
    """Result returned by an agent."""
    agent_name: str
    task_id: str
    success: bool
    output_data: Dict[str, Any]
    errors: List[str]
    execution_time: float

@dataclass
class QualityFeedback:
    """Feedback for refinement."""
    low_scoring_dimensions: List[str]
    specific_issues: Dict[str, str]  # dimension -> issue description
    suggested_actions: List[str]
    target_agents: List[str]  # agents that should act on feedback
```

## Correctness Properties


*A property is a characteristic or behavior that should hold true across all valid executions of a system—essentially, a formal statement about what the system should do. Properties serve as the bridge between human-readable specifications and machine-verifiable correctness guarantees.*

### Property 1: Multi-Format Text Extraction Consistency

*For any* supported file format (PDF, DOCX, Markdown, CSV) containing known text content, extracting text from that file should produce output that contains the original text content.

**Validates: Requirements 1.1, 1.2, 1.3, 1.4**

### Property 2: File Consolidation Completeness

*For any* set of uploaded files, the consolidated normalized text should contain text content from all successfully processed files.

**Validates: Requirements 1.6**

### Property 3: Citation Preservation

*For any* text containing inline citations, extracting and normalizing that text should preserve all citation markers and reference information.

**Validates: Requirements 1.7**

### Property 4: Unsupported Format Error Handling

*For any* file with an unsupported format, the Input Processor should return an error message that describes the format issue.

**Validates: Requirements 1.8**

### Property 5: Task Decomposition Validity

*For any* paper generation request, the Orchestrator should produce a task list where every task has a valid agent assignment and all dependencies are satisfiable.

**Validates: Requirements 2.1**

### Property 6: Dependency-Respecting Execution Order

*For any* set of tasks with dependencies, the Orchestrator should determine an execution order where no task executes before its dependencies are complete.

**Validates: Requirements 2.2**

### Property 7: State Update After Agent Completion

*For any* agent task execution, when the agent completes successfully, the shared state should contain the agent's output data.

**Validates: Requirements 2.4**

### Property 8: Threshold-Based Refinement Triggering

*For any* quality scores where at least one dimension falls below its threshold, the Orchestrator should trigger a refinement cycle targeting the low-scoring dimensions.

**Validates: Requirements 2.6, 11.2, 11.3, 11.4**

### Property 9: Refinement Cycle Limit Enforcement

*For any* execution with refinement cycles, the cycle count should never exceed the configured maximum, and execution should terminate when the limit is reached.

**Validates: Requirements 2.7, 11.5**

### Property 10: Completion Signaling

*For any* execution where all tasks are complete and all quality scores meet thresholds, the Orchestrator should signal completion and not trigger additional refinement cycles.

**Validates: Requirements 2.8, 11.6**

### Property 11: Section Detection Completeness

*For any* document containing standard research section headers (Introduction, Methodology, Results, etc.), the Document Understanding Agent should detect those sections with their correct boundaries.

**Validates: Requirements 3.1**

### Property 12: Missing Section Identification

*For any* document structure, the Document Understanding Agent should identify all required sections that are not present in the detected sections.

**Validates: Requirements 3.2**

### Property 13: Non-Standard Order Detection

*For any* document where sections appear in non-standard order (e.g., Results before Methodology), the Document Understanding Agent should suggest restructuring.

**Validates: Requirements 3.3**

### Property 14: Structured Output Format

*For any* document analysis, the Document Understanding Agent should output a structure containing sections, confidence scores, and suggestions in the expected schema format.

**Validates: Requirements 3.4**

### Property 15: Formality Improvement

*For any* informal text, the Scientific Writing Agent should produce output with higher formality score than the input.

**Validates: Requirements 4.1**

### Property 16: Terminology Preservation

*For any* text containing domain-specific technical terms, the Scientific Writing Agent should preserve those exact terms in the enhanced output.

**Validates: Requirements 4.3**

### Property 17: Missing Section Generation

*For any* document with missing required sections, the Scientific Writing Agent should generate content for those sections.

**Validates: Requirements 4.4**

### Property 18: Keyword Generation

*For any* document without keywords, the Scientific Writing Agent should generate a list of keywords that appear in the document content.

**Validates: Requirements 4.5**

### Property 19: Semantic Similarity Preservation

*For any* text enhancement, the semantic similarity between input and output (measured by sentence embeddings) should exceed a threshold (e.g., 0.7), indicating meaning preservation.

**Validates: Requirements 4.6**

### Property 20: Dataset Statistical Description

*For any* CSV dataset, the Data & Figure Agent should generate statistical descriptions (mean, median, distribution, etc.) that accurately reflect the data.

**Validates: Requirements 5.1**

### Property 21: Figure Caption Generation

*For any* figure reference in the document, the Data & Figure Agent should generate a descriptive caption.

**Validates: Requirements 5.2**

### Property 22: LaTeX Figure Syntax Validity

*For any* generated figure environment, the LaTeX syntax should be valid and match the standard figure environment pattern (\\begin{figure}...\\end{figure} with required elements).

**Validates: Requirements 5.3**

### Property 23: Sequential Figure Numbering

*For any* document with multiple figures and tables, they should be numbered sequentially (1, 2, 3, ...) without gaps or duplicates.

**Validates: Requirements 5.4**

### Property 24: Figure Placement Specifiers

*For any* generated figure environment, it should include valid LaTeX placement specifiers ([htbp] or similar).

**Validates: Requirements 5.5**

### Property 25: Figure File Reference Accuracy

*For any* set of provided figure files, all filenames referenced in the LaTeX output should correspond to actual provided files.

**Validates: Requirements 5.6**

### Property 26: Citation Format Conversion

*For any* document with inline citations, converting to a target format (IEEE/ACM/Springer) should produce citations that match the format's specification.

**Validates: Requirements 6.1**

### Property 27: BibTeX Entry Completeness

*For any* detected citation, the Citation Agent should generate a corresponding BibTeX entry in the bibliography.

**Validates: Requirements 6.2**

### Property 28: Citation Deduplication

*For any* document with duplicate citations (same DOI or title), the final bibliography should contain only one entry per unique reference.

**Validates: Requirements 6.3**

### Property 29: Citation-Bibliography Bidirectional Consistency

*For any* processed document, every inline citation should have a corresponding bibliography entry, and every bibliography entry should be cited at least once in the text.

**Validates: Requirements 6.4, 6.6, 6.7**

### Property 30: Gap Analysis Execution

*For any* document with Introduction and Related Work sections, the Gap Detection Agent should produce a gap analysis containing identified gaps and suggestions.

**Validates: Requirements 7.1**

### Property 31: Comparative Discussion Detection

*For any* Related Work section lacking comparative phrases (e.g., "compared to", "unlike"), the Gap Detection Agent should flag missing comparisons.

**Validates: Requirements 7.2**

### Property 32: Citation Recency Analysis

*For any* set of citations, the Gap Detection Agent should calculate the percentage from the last 3 years and flag if below threshold (e.g., < 20%).

**Validates: Requirements 7.3**

### Property 33: Gap Improvement Suggestions

*For any* identified research gap, the Gap Detection Agent should provide at least one specific suggestion for addressing it.

**Validates: Requirements 7.5**

### Property 34: Gap Justification Generation

*For any* gap analysis with identified gaps, the Gap Detection Agent should generate a justification paragraph that can be inserted into the paper.

**Validates: Requirements 7.6**

### Property 35: Gap Score Range Validity

*For any* gap analysis, the gap clarity score should be a number between 0 and 100 inclusive.

**Validates: Requirements 7.7**

### Property 36: Self-Repetition Detection

*For any* document containing the same phrase (> 5 words) in multiple sections, the Plagiarism Agent should detect and report those repetitions.

**Validates: Requirements 8.1**

### Property 37: Generic Template Identification

*For any* document containing known generic academic template phrases, the Plagiarism Agent should identify them.

**Validates: Requirements 8.2**

### Property 38: Semantic Similarity Detection

*For any* document with paraphrased content (high semantic similarity but different wording), the Plagiarism Agent should detect the similarity.

**Validates: Requirements 8.3**

### Property 39: High-Risk Phrase Flagging

*For any* document containing phrases known to trigger plagiarism detectors, the Plagiarism Agent should flag them.

**Validates: Requirements 8.4**

### Property 40: Plagiarism Risk Score Range

*For any* plagiarism analysis, the overall risk score should be a number between 0 and 100 inclusive.

**Validates: Requirements 8.5**

### Property 41: Rephrasing Suggestion Generation

*For any* high-risk content flagged by the Plagiarism Agent, at least one rephrasing alternative should be suggested.

**Validates: Requirements 8.6**

### Property 42: Structural Completeness Scoring

*For any* document, the structural completeness score should increase monotonically as more required sections are present.

**Validates: Requirements 9.1**

### Property 43: Academic Tone Scoring

*For any* two documents where one is more formal than the other, the more formal document should receive a higher academic tone score.

**Validates: Requirements 9.2**

### Property 44: Coherence Scoring

*For any* two documents where one has better logical flow between sections, that document should receive a higher coherence score.

**Validates: Requirements 9.3**

### Property 45: Citation Consistency Scoring

*For any* document, the citation consistency score should reflect the percentage of citations that are properly formatted and have corresponding bibliography entries.

**Validates: Requirements 9.4**

### Property 46: Gap Clarity Score Reflection

*For any* document, the Quality Agent's research gap clarity score should match the Gap Detection Agent's gap clarity score.

**Validates: Requirements 9.5**

### Property 47: Plagiarism Risk Score Inversion

*For any* document, the Quality Agent's plagiarism score should equal 100 minus the Plagiarism Agent's risk score.

**Validates: Requirements 9.6**

### Property 48: LaTeX Syntax Validation

*For any* LaTeX document, the Quality Agent should correctly identify syntax errors (score = 0) and valid syntax (score = 100).

**Validates: Requirements 9.7**

### Property 49: Template Compliance Scoring

*For any* document and selected template, the template compliance score should reflect the percentage of template requirements met.

**Validates: Requirements 9.8, 14.7**

### Property 50: Quality Feedback Generation

*For any* quality scores with dimensions below threshold, the Quality Agent should generate specific feedback for each low-scoring dimension.

**Validates: Requirements 9.10**

### Property 51: Template Application Correctness

*For any* selected template (IEEE/ACM/Springer/Thesis), the LaTeX Agent should apply the corresponding template structure and formatting rules.

**Validates: Requirements 10.1, 14.6**

### Property 52: Section Order Preservation

*For any* document with structured sections, the LaTeX output should contain those sections in the standard academic order (Title, Abstract, Introduction, ..., Conclusion, References).

**Validates: Requirements 10.2**

### Property 53: Figure Environment Insertion

*For any* document with figures, the LaTeX output should contain properly formatted figure environments with correct \\ref commands for cross-references.

**Validates: Requirements 10.3**

### Property 54: Bibliography Attachment

*For any* document with citations, the LaTeX output should include \\bibliography command referencing the correct .bib file.

**Validates: Requirements 10.4**

### Property 55: Main.tex Completeness

*For any* generated LaTeX project, the main.tex file should contain all required LaTeX elements: \\documentclass, \\begin{document}, \\end{document}, and all sections.

**Validates: Requirements 10.5**

### Property 56: BibTeX File Completeness

*For any* generated LaTeX project, the references.bib file should contain BibTeX entries for all citations in the document.

**Validates: Requirements 10.6**

### Property 57: Figures Folder Structure

*For any* generated LaTeX project with figures, a figures folder should exist and contain all referenced figure files.

**Validates: Requirements 10.7**

### Property 58: Template Files Inclusion

*For any* generated LaTeX project using a specific template, all necessary template files (.cls, .sty) should be included in the project.

**Validates: Requirements 10.8**

### Property 59: LaTeX Compilation Success

*For any* generated LaTeX project, running pdflatex should complete without errors (exit code 0).

**Validates: Requirements 10.10**

### Property 60: PDF Generation Round-Trip

*For any* generated LaTeX project, compiling the LaTeX source should produce a valid PDF file that can be opened and rendered.

**Validates: Requirements 10.11**

### Property 61: Refinement Cycle Logging

*For any* execution with refinement cycles, each cycle should be recorded in the execution log with timestamp and reason.

**Validates: Requirements 11.7**

### Property 62: Agent Contract Conformance

*For any* agent execution, the input and output data should conform to the agent's defined JSON schema.

**Validates: Requirements 13.3**

### Property 63: Inter-Agent Message Validity

*For any* message passed between agents, it should be valid JSON and conform to the expected message schema.

**Validates: Requirements 13.4**

### Property 64: Custom Template Application

*For any* user-uploaded custom template, the system should parse its structure and apply it to generate LaTeX output.

**Validates: Requirements 14.5, 14.8**

### Property 65: File Upload Error Descriptiveness

*For any* failed file upload, the error message should describe the specific failure reason (format unsupported, file corrupted, etc.).

**Validates: Requirements 15.1**

### Property 66: Extraction Error File Identification

*For any* text extraction failure, the error message should include the filename that caused the error.

**Validates: Requirements 15.2**

### Property 67: Compilation Error Reporting

*For any* LaTeX compilation failure, the system should capture and return the compilation error log.

**Validates: Requirements 15.3**

### Property 68: Agent Failure Resilience

*For any* agent failure during execution, the system should log the failure and continue executing remaining independent agents.

**Validates: Requirements 15.4**

### Property 69: Max Cycle Output Delivery

*For any* execution that reaches maximum refinement cycles without meeting thresholds, the system should return the best available output with a notification about unmet thresholds.

**Validates: Requirements 15.5**

### Property 70: Unexpected Error Handling

*For any* unexpected error during execution, the system should catch the error, log it for debugging, and return a user-friendly error message.

**Validates: Requirements 15.8**

## Error Handling

### Input Processing Errors

**File Format Errors:**
- Unsupported formats: Return HTTP 400 with descriptive message
- Corrupted files: Return HTTP 400 with file-specific error
- Empty files: Return HTTP 400 indicating no content

**Extraction Errors:**
- PDF extraction failure: Log error, attempt text recovery, notify user
- OCR failure: Log error, skip image, continue with other files
- CSV parsing error: Return HTTP 400 with row/column information

### Agent Execution Errors

**Agent Failure Handling:**
- Catch all exceptions within agent execution
- Log full stack trace for debugging
- Update shared state with error status
- Allow Orchestrator to decide whether to continue or abort

**Timeout Handling:**
- Set timeout for each agent (configurable, default 5 minutes)
- If timeout exceeded, terminate agent and log timeout error
- Continue with remaining agents if possible

**LLM API Errors:**
- Rate limiting: Implement exponential backoff retry (max 3 attempts)
- API unavailable: Return HTTP 503 with retry-after header
- Invalid response: Log error, use fallback heuristics where possible

### Quality Threshold Errors

**Unmet Thresholds After Max Cycles:**
- Log all quality scores and feedback
- Generate detailed report of unmet requirements
- Return best available output with warning
- Provide specific recommendations for manual improvement

**Compilation Errors:**
- Capture full LaTeX error log
- Attempt to identify specific error location
- Suggest fixes for common errors (missing packages, syntax errors)
- Return source files even if compilation fails

### State Management Errors

**State Corruption:**
- Implement state validation after each agent update
- If corruption detected, attempt rollback to last valid state
- If rollback fails, abort execution and return error

**Concurrent Access:**
- Use locking mechanism for shared state updates
- Implement retry logic for lock acquisition
- Timeout after 30 seconds and return error

### Frontend-Backend Communication Errors

**WebSocket Disconnection:**
- Implement automatic reconnection with exponential backoff
- Queue updates during disconnection
- Replay queued updates on reconnection

**Request Timeout:**
- Set timeout for long-running operations (default 10 minutes)
- Provide progress updates every 30 seconds
- Allow user to cancel operation

## Testing Strategy

### Dual Testing Approach

AutoPaper requires both unit testing and property-based testing for comprehensive coverage:

**Unit Tests** focus on:
- Specific examples of file format extraction
- Edge cases (empty files, malformed citations, missing sections)
- Error conditions (unsupported formats, API failures, compilation errors)
- Integration points between agents and shared state
- Template-specific formatting rules

**Property-Based Tests** focus on:
- Universal properties that hold across all inputs
- Format-agnostic extraction consistency
- Agent contract conformance across random inputs
- Quality score monotonicity and range validity
- Round-trip properties (LaTeX generation → compilation → PDF)

### Property-Based Testing Configuration

**Framework Selection:**
- Python: Use Hypothesis for property-based testing
- Minimum 100 iterations per property test (due to randomization)
- Use shrinking to find minimal failing examples

**Test Tagging:**
Each property test must reference its design document property:
```python
@given(document=documents(), template=templates())
def test_template_application_correctness(document, template):
    """
    Feature: autopaper, Property 51: Template Application Correctness
    For any selected template, the LaTeX Agent should apply the 
    corresponding template structure and formatting rules.
    """
    result = latex_agent.generate_project(document, template)
    assert_template_applied(result, template)
```

### Test Data Generators

**Document Generators:**
- Generate random research documents with varying section completeness
- Generate documents with different citation formats
- Generate documents with intentional quality issues (informal tone, missing sections)

**File Format Generators:**
- Generate PDFs with known text content using reportlab
- Generate DOCX files with known text using python-docx
- Generate markdown files with various structures
- Generate CSV files with statistical data

**Citation Generators:**
- Generate citations in various formats (IEEE, ACM, Springer, informal)
- Generate BibTeX entries with varying completeness
- Generate documents with citation consistency issues

### Integration Testing

**End-to-End Pipeline Tests:**
- Upload files → Extract → Analyze → Enhance → Generate LaTeX → Compile PDF
- Test with real research papers from arXiv
- Verify output quality meets minimum thresholds
- Test refinement cycles with intentionally low-quality inputs

**Agent Interaction Tests:**
- Test Orchestrator coordination with multiple agents
- Test shared state updates and consistency
- Test feedback loops between Quality Agent and Writing Agent
- Test concurrent agent execution

### Performance Testing

**Scalability Tests:**
- Test with varying numbers of input files (1, 10, 50, 100)
- Test with varying document sizes (1 page, 10 pages, 50 pages)
- Measure agent execution times
- Identify bottlenecks in pipeline

**Load Testing:**
- Simulate multiple concurrent users
- Test API rate limiting and queuing
- Test WebSocket connection limits
- Measure response times under load

### Template Compliance Testing

**Template-Specific Tests:**
- For each supported template (IEEE, ACM, Springer, Thesis):
  - Verify correct document class
  - Verify required packages are included
  - Verify section formatting matches template
  - Verify citation format matches template
  - Verify compilation succeeds with template

**Custom Template Tests:**
- Test parsing of user-uploaded templates
- Test application of custom formatting rules
- Test error handling for malformed templates

### Quality Metric Validation

**Metric Accuracy Tests:**
- Verify structural completeness calculation
- Verify academic tone scoring with known formal/informal texts
- Verify coherence scoring with known coherent/incoherent texts
- Verify citation consistency detection
- Verify plagiarism risk scoring with known problematic texts

**Threshold Tuning Tests:**
- Test refinement triggering at various threshold levels
- Measure false positive/negative rates for quality issues
- Optimize thresholds based on real paper corpus

### Error Handling Tests

**Failure Mode Tests:**
- Test with corrupted files
- Test with unsupported formats
- Test with malformed LaTeX
- Test with API failures (mock LLM unavailability)
- Test with timeout scenarios
- Test with state corruption

**Recovery Tests:**
- Test retry logic for transient failures
- Test rollback on state corruption
- Test graceful degradation when agents fail
- Test output delivery after max refinement cycles

### Continuous Integration

**CI Pipeline:**
1. Run unit tests on every commit
2. Run property tests (100 iterations) on every PR
3. Run integration tests on main branch
4. Run performance tests weekly
5. Generate coverage reports (target: > 80%)

**Test Environment:**
- Use Docker containers for consistent environment
- Mock LLM APIs for deterministic testing
- Use test fixtures for common document structures
- Maintain test corpus of real research papers
