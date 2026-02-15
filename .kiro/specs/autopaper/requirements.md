# Requirements Document: AutoPaper

## Introduction

AutoPaper is an AI-powered agentic multi-agent research automation system that autonomously transforms unstructured research artifacts (notes, PDFs, DOCX, markdown, CSV, images) into publication-ready LaTeX research papers with proper academic structure. The system implements 10 specialized agents that collaborate through iterative refinement cycles to produce high-quality, academically compliant research papers.

## Glossary

- **System**: The AutoPaper application
- **Orchestrator**: The central agent that coordinates all other agents
- **Input_Processor**: Agent responsible for extracting and normalizing text from various file formats
- **Document_Understanding_Agent**: Agent that analyzes document structure and identifies sections
- **Scientific_Writing_Agent**: Agent that converts notes to formal academic prose
- **Data_Figure_Agent**: Agent that processes datasets and generates figure descriptions
- **Citation_Agent**: Agent that manages citations and references
- **Gap_Detection_Agent**: Agent that identifies research gaps
- **Plagiarism_Agent**: Agent that estimates plagiarism risk
- **Quality_Agent**: Agent that scores document quality and compliance
- **LaTeX_Agent**: Agent that generates final LaTeX output
- **Agent**: A specialized autonomous component that performs specific tasks
- **Refinement_Cycle**: An iterative process where agents critique and improve outputs
- **Quality_Threshold**: Minimum acceptable score for document quality metrics
- **Template**: A LaTeX document format (IEEE, ACM, Springer, Thesis, Custom)
- **Research_Artifact**: Input files containing research content (PDFs, DOCX, markdown, CSV, images)

## Requirements

### Requirement 1: Multi-Format Input Processing

**User Story:** As a researcher, I want to upload multiple file formats containing my research, so that I can consolidate all my work regardless of format.

#### Acceptance Criteria

1. WHEN a user uploads a PDF file, THE Input_Processor SHALL extract text content using PyMuPDF
2. WHEN a user uploads a DOCX file, THE Input_Processor SHALL extract text content using python-docx
3. WHEN a user uploads a Markdown file, THE Input_Processor SHALL parse and extract text content
4. WHEN a user uploads a CSV file, THE Input_Processor SHALL parse tabular data
5. WHEN a user uploads an image file, THE Input_Processor SHALL extract text using Tesseract OCR
6. WHEN multiple files are uploaded, THE Input_Processor SHALL consolidate all extracted content into normalized text
7. WHEN text is extracted from any format, THE Input_Processor SHALL detect and preserve inline citations and references
8. IF a file format is unsupported, THEN THE Input_Processor SHALL return a descriptive error message

### Requirement 2: Orchestrator Agent Coordination

**User Story:** As the system, I want a central orchestrator to manage all agents, so that tasks are executed in the correct order with proper coordination.

#### Acceptance Criteria

1. THE Orchestrator SHALL decompose the paper generation task into subtasks assigned to specialized agents
2. WHEN subtasks are created, THE Orchestrator SHALL determine the execution order based on dependencies
3. THE Orchestrator SHALL maintain a shared state accessible to all agents
4. WHEN an agent completes a task, THE Orchestrator SHALL update the shared state with the results
5. THE Orchestrator SHALL implement feedback loops where agents can critique other agents' outputs
6. WHEN quality scores fall below the Quality_Threshold, THE Orchestrator SHALL trigger refinement cycles
7. THE Orchestrator SHALL track the number of refinement cycles and prevent infinite loops
8. WHEN all tasks are complete and quality thresholds are met, THE Orchestrator SHALL signal completion

### Requirement 3: Document Structure Understanding

**User Story:** As a researcher, I want the system to understand my document structure, so that it can identify missing sections and suggest improvements.

#### Acceptance Criteria

1. WHEN normalized text is provided, THE Document_Understanding_Agent SHALL detect existing research sections (Title, Abstract, Keywords, Introduction, Related Work, Methodology, Results, Discussion, Conclusion)
2. WHEN sections are detected, THE Document_Understanding_Agent SHALL identify missing required sections
3. WHEN section order is non-standard, THE Document_Understanding_Agent SHALL suggest restructuring
4. THE Document_Understanding_Agent SHALL output a structured representation of detected sections with confidence scores
5. WHEN section boundaries are ambiguous, THE Document_Understanding_Agent SHALL use heuristics to determine the most likely structure

### Requirement 4: Scientific Writing Enhancement

**User Story:** As a researcher, I want my informal notes converted to formal academic prose, so that my paper meets publication standards.

#### Acceptance Criteria

1. WHEN informal text is provided, THE Scientific_Writing_Agent SHALL convert it to formal academic prose
2. WHEN incomplete ideas are detected, THE Scientific_Writing_Agent SHALL expand them with appropriate academic context
3. THE Scientific_Writing_Agent SHALL maintain domain-specific terminology during conversion
4. WHEN a section is missing, THE Scientific_Writing_Agent SHALL generate placeholder content based on available context
5. WHEN keywords are missing, THE Scientific_Writing_Agent SHALL generate relevant keywords from the document content
6. THE Scientific_Writing_Agent SHALL preserve the original meaning while improving clarity and formality

### Requirement 5: Data and Figure Processing

**User Story:** As a researcher, I want the system to interpret my datasets and generate figure descriptions, so that my data is properly presented in the paper.

#### Acceptance Criteria

1. WHEN a CSV dataset is provided, THE Data_Figure_Agent SHALL interpret the data and generate statistical explanations
2. WHEN figures are referenced, THE Data_Figure_Agent SHALL generate descriptive captions
3. THE Data_Figure_Agent SHALL insert LaTeX figure environments with proper syntax
4. THE Data_Figure_Agent SHALL auto-number figures and tables sequentially
5. THE Data_Figure_Agent SHALL validate figure placement according to LaTeX best practices
6. WHEN figure files are provided, THE Data_Figure_Agent SHALL reference them correctly in the LaTeX output

### Requirement 6: Citation and Reference Management

**User Story:** As a researcher, I want my citations formatted correctly, so that my paper meets journal requirements.

#### Acceptance Criteria

1. WHEN inline citations are detected, THE Citation_Agent SHALL convert them to the selected citation format (IEEE, ACM, Springer)
2. THE Citation_Agent SHALL generate BibTeX entries for all detected references
3. THE Citation_Agent SHALL remove duplicate citations
4. THE Citation_Agent SHALL check citation consistency throughout the document
5. WHEN a DOI is available, THE Citation_Agent SHALL fetch metadata to complete BibTeX entries
6. THE Citation_Agent SHALL ensure all inline citations have corresponding bibliography entries
7. THE Citation_Agent SHALL ensure all bibliography entries are cited in the text

### Requirement 7: Research Gap Detection

**User Story:** As a researcher, I want the system to identify gaps in my research discussion, so that I can strengthen my contribution claims.

#### Acceptance Criteria

1. WHEN Introduction and Related Work sections are provided, THE Gap_Detection_Agent SHALL analyze them for research gaps
2. THE Gap_Detection_Agent SHALL identify missing comparative discussions
3. THE Gap_Detection_Agent SHALL identify missing recent citations (within last 3 years)
4. THE Gap_Detection_Agent SHALL identify underexplored research dimensions
5. THE Gap_Detection_Agent SHALL suggest specific improvements to address identified gaps
6. THE Gap_Detection_Agent SHALL generate gap justification paragraphs that can be inserted into the paper
7. THE Gap_Detection_Agent SHALL output a gap analysis score indicating the strength of the research positioning

### Requirement 8: Plagiarism Risk Estimation

**User Story:** As a researcher, I want to check for potential plagiarism issues, so that I can address them before submission.

#### Acceptance Criteria

1. WHEN document text is provided, THE Plagiarism_Agent SHALL detect self-repetition across sections
2. THE Plagiarism_Agent SHALL identify generic template sentences commonly found in academic papers
3. THE Plagiarism_Agent SHALL perform semantic similarity scans to detect paraphrased content
4. THE Plagiarism_Agent SHALL flag high-risk phrasing that may trigger plagiarism detection tools
5. THE Plagiarism_Agent SHALL calculate an overall plagiarism risk score (0-100)
6. WHEN high-risk content is detected, THE Plagiarism_Agent SHALL suggest rephrasing alternatives
7. THE Plagiarism_Agent SHALL distinguish between acceptable academic conventions and problematic repetition

### Requirement 9: Quality and Compliance Scoring

**User Story:** As a researcher, I want the system to evaluate my paper quality, so that I know if it meets publication standards.

#### Acceptance Criteria

1. THE Quality_Agent SHALL score structural completeness (0-100) based on presence of required sections
2. THE Quality_Agent SHALL score academic tone (0-100) based on formality and style
3. THE Quality_Agent SHALL score coherence (0-100) based on logical flow between sections
4. THE Quality_Agent SHALL score citation consistency (0-100) based on proper citation usage
5. THE Quality_Agent SHALL score research gap clarity (0-100) based on Gap_Detection_Agent output
6. THE Quality_Agent SHALL score plagiarism risk (0-100) based on Plagiarism_Agent output
7. THE Quality_Agent SHALL validate LaTeX syntax correctness
8. THE Quality_Agent SHALL check template compliance for the selected format
9. WHEN any score falls below the Quality_Threshold, THE Quality_Agent SHALL trigger a refinement cycle
10. THE Quality_Agent SHALL provide specific feedback for each low-scoring metric

### Requirement 10: LaTeX Synthesis and Output Generation

**User Story:** As a researcher, I want a complete LaTeX project that compiles successfully, so that I can submit it to journals or conferences.

#### Acceptance Criteria

1. WHEN a template is selected (IEEE, ACM, Springer, Thesis, Custom), THE LaTeX_Agent SHALL apply the corresponding LaTeX template
2. THE LaTeX_Agent SHALL insert all structured sections in the correct order
3. THE LaTeX_Agent SHALL insert figure and table environments with proper references
4. THE LaTeX_Agent SHALL attach the bibliography using BibTeX
5. THE LaTeX_Agent SHALL generate a main.tex file with complete document structure
6. THE LaTeX_Agent SHALL generate a references.bib file with all citations
7. THE LaTeX_Agent SHALL create a figures folder structure for image assets
8. THE LaTeX_Agent SHALL include all necessary template files for compilation
9. THE LaTeX_Agent SHALL ensure the output is Overleaf-compatible
10. THE LaTeX_Agent SHALL validate that the generated LaTeX compiles without errors
11. THE LaTeX_Agent SHALL generate a PDF output from the LaTeX source

### Requirement 11: Iterative Refinement Workflow

**User Story:** As a researcher, I want the system to automatically improve the paper through multiple iterations, so that I get the highest quality output.

#### Acceptance Criteria

1. THE System SHALL implement an iterative workflow: Writing → Gap Detection → Plagiarism Check → Quality Scoring → Rewrite → Final Synthesis
2. WHEN quality scores are below threshold, THE System SHALL trigger the Scientific_Writing_Agent to revise content
3. WHEN gap scores are low, THE System SHALL trigger the Gap_Detection_Agent to enhance research positioning
4. WHEN plagiarism risk is high, THE System SHALL trigger the Plagiarism_Agent to suggest rephrasing
5. THE System SHALL limit refinement cycles to a maximum number to prevent infinite loops
6. WHEN all quality thresholds are met, THE System SHALL proceed to final synthesis
7. THE System SHALL log all refinement cycles for user visibility

### Requirement 12: Web Application Frontend

**User Story:** As a researcher, I want an intuitive web interface, so that I can easily use the system without technical expertise.

#### Acceptance Criteria

1. THE System SHALL provide a drag-and-drop file upload interface
2. THE System SHALL provide a template selector with previews of IEEE, ACM, Springer, Thesis, and Custom formats
3. THE System SHALL display an agent execution dashboard showing real-time progress
4. THE System SHALL display live LaTeX preview as the document is generated
5. THE System SHALL display a quality score panel with metrics for all quality dimensions
6. THE System SHALL implement a step-based workflow: Upload → Select Template → Review Structure → View Gap Analysis → View Plagiarism Score → Generate → Download
7. WHEN agents are executing, THE System SHALL show execution logs in real-time
8. WHEN refinement cycles occur, THE System SHALL display the cycle count and reasons
9. THE System SHALL provide download buttons for LaTeX source files and PDF output
10. THE System SHALL display academic scores, gap scores, and plagiarism risk scores prominently

### Requirement 13: Backend API and Agent Framework

**User Story:** As a developer, I want a modular backend architecture, so that the system is maintainable and extensible.

#### Acceptance Criteria

1. THE System SHALL implement a Flask-based REST API for frontend communication
2. THE System SHALL use a multi-agent framework (LangGraph or CrewAI style) for agent coordination
3. THE System SHALL define clear agent contracts with input/output schemas
4. THE System SHALL implement structured inter-agent communication using JSON messages
5. THE System SHALL maintain a shared memory state accessible to all agents
6. THE System SHALL support extensibility for future agents (journal recommendation, reviewer simulation, experiment design)
7. THE System SHALL allow agents to critique and refine each other's outputs through the Orchestrator
8. THE System SHALL integrate with LLM APIs (OpenAI, Anthropic, or local models) for text generation
9. THE System SHALL optionally integrate SciBERT for scientific text understanding
10. THE System SHALL handle concurrent agent execution where dependencies allow

### Requirement 14: Template Support and Customization

**User Story:** As a researcher, I want to select from multiple journal templates, so that my paper matches submission requirements.

#### Acceptance Criteria

1. THE System SHALL support IEEE conference paper template
2. THE System SHALL support ACM conference paper template
3. THE System SHALL support Springer journal article template
4. THE System SHALL support thesis/dissertation template
5. THE System SHALL support custom journal templates uploaded by the user
6. WHEN a template is selected, THE System SHALL apply template-specific formatting rules
7. THE System SHALL validate that generated content complies with template requirements (page limits, section structure, citation format)
8. WHEN a custom template is uploaded, THE System SHALL parse and apply its structure

### Requirement 15: Error Handling and User Feedback

**User Story:** As a researcher, I want clear error messages and feedback, so that I can understand and resolve issues.

#### Acceptance Criteria

1. WHEN file upload fails, THE System SHALL display a descriptive error message
2. WHEN text extraction fails, THE System SHALL indicate which file caused the error
3. WHEN LaTeX compilation fails, THE System SHALL display the compilation error log
4. WHEN an agent fails, THE System SHALL log the failure and continue with remaining agents where possible
5. WHEN quality thresholds cannot be met after maximum refinement cycles, THE System SHALL notify the user and provide the best available output
6. THE System SHALL provide progress indicators for long-running operations
7. THE System SHALL allow users to cancel ongoing operations
8. WHEN the system encounters unexpected errors, THE System SHALL log them for debugging and display a user-friendly message
