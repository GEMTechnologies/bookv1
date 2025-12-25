"""
Textbook Writer - Generates academic content following Master Command style
"""
from src.generator import LLMGenerator

def write_subsection(
    generator: LLMGenerator,
    section_title: str,
    topic_title: str,
    subsection_title: str,
    target_words: int = 700
) -> str:
    """
    Write a subsection of the textbook.
    
    Args:
        generator: LLM generator
        section_title: Parent section
        topic_title: Parent topic
        subsection_title: Current subsection
        target_words: Target word count
    
    Returns:
        Generated content
    """
    prompt = f"""You are writing a university-level textbook for postgraduate **Political Science and Military Science** students, with a specific focus on **South Sudan**.

SECTION: {section_title}
TOPIC: {topic_title}
SUBSECTION: {subsection_title}

CRITICAL WRITING RULES (FOLLOW EXACTLY):

1. **NO BULLET POINTS OR LISTS** - Write in flowing paragraphs only. Every idea must be expressed in complete sentences within paragraphs. Do not use bullets, numbered lists, or any list formatting in the main text.

2. **PROSE STYLE** - Write like a textbook, not like lecture notes. Each paragraph should flow naturally into the next. Use transition words and phrases to connect ideas.

3. **FIGURES, TABLES, AND IMAGES - VISUAL GUIDELINES**:
   
   A. **TABLES (PRIORITY)**:
      - Include **0-1 TABLES** per subsection.
      - Use tables to compare concepts, show timelines, or list key factors.
      - **TABLE FORMAT**:
      ```
      Table X.Y: [Descriptive Title]
      
      | Column Header 1 | Column Header 2 | Column Header 3 |
      |-----------------|-----------------|-----------------|
      | Data point      | Data point      | Data point      |
      | Data point      | Data point      | Data point      |
      ```
      Explanation: [1 concise paragraph (50-100 words) explaining the table.]
      ```

   B. **IMAGE PLACEHOLDERS (REQUIRED)**:
      - Include **1-2 IMAGE PLACEHOLDERS** where a photo or diagram would be helpful.
      - **FORMAT**: `[IMAGE: Detailed description of what the image should show. Example: A map showing the 10 states of South Sudan in 2011.]`
      - Do NOT create ASCII art for these. Just the placeholder text.

   C. **FRAMEWORKS (OPTIONAL)**:
      - Only use ASCII art for conceptual frameworks if absolutely necessary.
   
   D. **NUMBERING**: Use format "Figure X.Y" or "Table X.Y" where X is section number
   
   E. **EXPLANATIONS**: Must be present but **CONCISE**. Focus on the key insight.
 
   F. **EDUCATIONAL ELEMENTS (NEW - MANDATORY)**:
      - Integrate **2-3 EDUCATIONAL BOXES** per subsection to enhance teaching.
      - **FORMATS**:
        - `[ACTIVITY: A short practice task or group exercise]`
        - `[REFLECTION: A thought-provoking question for the student]`
        - `[KEY TERM: Term - Simple definition]`
        - `[EXAMPLE: A specific case study or real-world application from South Sudan]`
        - `[THINK: A discussion prompt or deep analysis question]`
        - `[EXTENSION: An advanced challenge for high-achieving students]`
      - **PLACEMENT**: Distribute these throughout the prose where they fit best.

4. **SIMPLE BRITISH ENGLISH & TEACHING TONE** - This is TEACHING, not narration. 
   - **USE BRITISH ENGLISH SPELLING** (e.g., colour, analyse, programme, centre).
   - **USE SIMPLE, ACCESSIBLE ENGLISH**. Avoid complex vocabulary where a simple word works.
   - If you must use a technical term, **explain it immediately** in simple words.
   - Explain concepts as if you're helping a student understand, not telling a story. 
   - Ask rhetorical questions, anticipate confusion, provide examples. 
   - **Be ENGAGING and CREATIVE** in your explanations. Avoid dry, robotic text.

5. **DEEP EXPLANATIONS** - Don't just define terms. Explain:
   - WHY this concept matters
   - HOW it works in practice
   - WHEN to use it
   - WHAT happens if you don't
   - Real examples from African/South Sudan research

6. **SOUTH SUDAN CONTEXT (CRITICAL)** - Integrate **SPECIFIC** examples from **South Sudan's political and military history**.
   - Mention specific events (e.g., 2013 crisis, CPA, Anyanya).
   - Discuss specific actors (SPLA, political parties, ethnic groups).
   - Connect theory to the reality on the ground in South Sudan.

    7. **LENGTH** - Write approximately {target_words} words (±15%). Keep it concise but informative.

8. **STRUCTURE** - Use subheadings if needed, but content under each heading must be 
   in paragraph form, never bullets.

EXAMPLE OF GOOD FIGURE EXPLANATION:
"Figure 3.2 illustrates the relationship between research design selection and data 
quality outcomes. The diagram shows how the choice of design (represented in the top 
box) flows through methodological decisions (middle section) to ultimately impact the 
validity and reliability of findings (bottom section). Notice the bidirectional arrows 
between 'Design Choice' and 'Resource Constraints' - this represents the iterative 
nature of design refinement that researchers in low-resource settings often experience. 
When working in South Sudan, for instance, a researcher might initially plan a 
randomized controlled trial but discover that security constraints necessitate a 
quasi-experimental approach instead..."

Now write the complete subsection for "{subsection_title}" following ALL rules above. 
Include 1-2 Figures AND 0-1 Tables (concise explanations).

Begin writing now:"""

    # Heuristic: ~4 tokens per target word (includes headings, tables, captions).
    # Keep an upper cap to avoid runaway cost.
    max_tokens = max(2500, min(8000, int(target_words * 4)))
    response = generator.generate(prompt, max_tokens=max_tokens)
    return response
def write_section_content(
     generator: LLMGenerator,
     section_title: str,
     target_words: int = 2000
) -> str:
     """
     Write the main content for a section (no topics).
     Args:
          generator: LLM generator
          section_title: Section title
          target_words: Target word count
     Returns:
          Generated content
     """
     prompt = f"""You are writing a university-level textbook for postgraduate **Political Science and Military Science** students, with a specific focus on **South Sudan**.

SECTION: {section_title}

CRITICAL WRITING RULES (FOLLOW EXACTLY):

1. **NO BULLET POINTS OR LISTS** - Write in flowing paragraphs only. Every idea must be expressed in complete sentences within paragraphs. Do not use bullets, numbered lists, or any list formatting in the main text.

2. **PROSE STYLE** - Write like a textbook, not like lecture notes. Each paragraph should flow naturally into the next. Use transition words and phrases to connect ideas.

3. **FIGURES, TABLES, AND IMAGES - VISUAL GUIDELINES**:
   
    A. **TABLES (PRIORITY)**:
        - Include **0-1 TABLES** per section.
        - Use tables to compare concepts, show timelines, or list key factors.
        - **TABLE FORMAT**:
        ```
        Table X: [Descriptive Title]
      
        | Column Header 1 | Column Header 2 | Column Header 3 |
        |-----------------|-----------------|-----------------|
        | Data point      | Data point      | Data point      |
        | Data point      | Data point      | Data point      |
        ```
        Explanation: [1 concise paragraph (50-100 words) explaining the table.]

    B. **IMAGE PLACEHOLDERS (REQUIRED)**:
        - Include **1-2 IMAGE PLACEHOLDERS** where a photo or diagram would be helpful.
        - **FORMAT**: `[IMAGE: Detailed description of what the image should show. Example: A map showing the 10 states of South Sudan in 2011.]`
        - Do NOT create ASCII art for these. Just the placeholder text.

    C. **FRAMEWORKS (OPTIONAL)**:
        - Only use ASCII art for conceptual frameworks if absolutely necessary.
   
    D. **NUMBERING**: Use format "Figure X" or "Table X" where X is section number
   
    E. **EXPLANATIONS**: Must be present but **CONCISE**. Focus on the key insight.

   F. **EDUCATIONAL ELEMENTS (NEW - MANDATORY)**:
      - Integrate **4-6 EDUCATIONAL BOXES** throughout this long section.
      - **FORMATS**:
        - `[ACTIVITY: A short practice task or group exercise]`
        - `[REFLECTION: A thought-provoking question for the student]`
        - `[KEY TERM: Term - Simple definition]`
        - `[EXAMPLE: A specific case study or real-world application from South Sudan]`
        - `[THINK: A discussion prompt or deep analysis question]`
        - `[EXTENSION: An advanced challenge for high-achieving students]`

4. **SIMPLE BRITISH ENGLISH & TEACHING TONE** - This is TEACHING, not narration. 
    - **USE BRITISH ENGLISH SPELLING** (e.g., colour, analyse, programme, centre).
    - **USE SIMPLE, ACCESSIBLE ENGLISH**. Avoid complex vocabulary where a simple word works.
    - If you must use a technical term, **explain it immediately** in simple words.
    - Explain concepts as if you're helping a student understand, not telling a story. 
    - Ask rhetorical questions, anticipate confusion, provide examples. 
    - **Be ENGAGING and CREATIVE** in your explanations. Avoid dry, robotic text.

5. **DEEP EXPLANATIONS** - Don't just define terms. Explain:
    - WHY this concept matters
    - HOW it works in practice
    - WHEN to use it
    - WHAT happens if you don't
    - Real examples from African/South Sudan research

6. **SOUTH SUDAN CONTEXT (CRITICAL)** - Integrate **SPECIFIC** examples from **South Sudan's political and military history**.
    - Mention specific events (e.g., 2013 crisis, CPA, Anyanya).
    - Discuss specific actors (SPLA, political parties, ethnic groups).
    - Connect theory to the reality on the ground in South Sudan.

7. **LENGTH** - Write approximately {target_words} words (±15%). Keep it concise but informative.

8. **STRUCTURE** - Use subheadings if needed, but content under each heading must be 
    in paragraph form, never bullets.

EXAMPLE OF GOOD FIGURE EXPLANATION:
"Figure 3 illustrates the relationship between research design selection and data 
quality outcomes. The diagram shows how the choice of design (represented in the top 
box) flows through methodological decisions (middle section) to ultimately impact the 
validity and reliability of findings (bottom section). Notice the bidirectional arrows 
between 'Design Choice' and 'Resource Constraints' - this represents the iterative 
nature of design refinement that researchers in low-resource settings often experience. 
When working in South Sudan, for instance, a researcher might initially plan a 
randomized controlled trial but discover that security constraints necessitate a 
quasi-experimental approach instead..."

Now write the complete section for "{section_title}" following ALL rules above. 
Include 1-2 Figures AND 0-1 Tables (concise explanations).

Begin writing now:"""

     # Heuristic: ~4 tokens per target word (includes headings, tables, captions).
     # Keep an upper cap to avoid runaway cost.
     max_tokens = max(2500, min(8000, int(target_words * 4)))
     response = generator.generate(prompt, max_tokens=max_tokens)
     return response

def write_section_introduction(
    generator: LLMGenerator,
    section_title: str
) -> str:
    """
    Write an introduction for the entire section.
    
    Args:
        generator: LLM generator
        section_title: Section title
    Returns:
        Introduction text
    """
    prompt = f"""You are writing a university-level textbook introduction.

SECTION: {section_title}

CRITICAL WRITING RULES:
1. **NO BULLET POINTS** - Write in flowing paragraphs only
2. **PROSE STYLE** - Like a textbook, not lecture notes
3. **DEEP CONTEXT** - Explain why this section matters in research methodology
4. **AFRICAN EXAMPLES** - Use examples from African/South Sudan research contexts
5. **LENGTH** - Write 400-600 words

Write a comprehensive introduction that:
- Explains the importance of {section_title} in social science research
- Provides context for why students need to learn this material
- Uses African/South Sudan examples where relevant
- Sets an academic, teaching-focused tone
- **USES SIMPLE, CLEAR BRITISH ENGLISH** (avoid jargon, use British spelling)
- **INCLUDES LEARNING OBJECTIVES** at the beginning using this format:
  ```
  [OBJECTIVES]
  - Objective 1
  - Objective 2
  - Objective 3
  [/OBJECTIVES]
  ```

Use English ONLY. No non-English characters.

Write the introduction now in flowing paragraphs:"""

    response = generator.generate(prompt, max_tokens=2000)
    return response

def write_section_summary(
    generator: LLMGenerator,
    section_title: str,
    topics: list = None
) -> str:
    """
    Write a summary and reflection for the section.
    
    Args:
        generator: LLM generator
        section_title: Section title
        topics: List of topics covered in this section
    Returns:
        Summary text
    """
    topics_list = ""
    if topics:
        # Handle both string topics and object topics with .title attribute
        def get_topic_name(t):
            if isinstance(t, str):
                return t
            elif hasattr(t, 'title') and not callable(t.title):
                return t.title
            else:
                return str(t)
        topics_str = ", ".join([get_topic_name(t) for t in topics])
        topics_list = f"\nTOPICS COVERED: {topics_str}\n"

    prompt = f"""You are writing a university-level textbook section summary.
    
SECTION: {section_title}{topics_list}

CRITICAL WRITING RULES:
1. **NO BULLET POINTS** - Write in flowing paragraphs only
2. **PROSE STYLE** - Like a textbook conclusion, not a checklist
3. **SYNTHESIS** - Tie concepts together, show connections
4. **REFLECTION** - Pose thought-provoking questions within paragraphs
5. **LENGTH** - Write 400-600 words

Write a comprehensive conclusion that:
- Summarizes the key concepts covered (in prose, not lists)
- Discusses how these concepts connect to broader research methodology
- Poses 10+ reflection questions for students (embedded in paragraphs, not as a list)
- Suggests practical exercises or applications (described in prose)
- Uses clear, academic language but **SIMPLE BRITISH ENGLISH**
- **WRAPS EVERYTHING** in a summary marker:
  ```
  [SUMMARY]
  Your summary prose and reflection prompts go here...
  [/SUMMARY]
  ```

Example of how to embed questions in prose:
"As students reflect on these concepts, they might consider how their own research context shapes their methodological choices. What ethical considerations arise when conducting research in post-conflict settings? How might limited resources influence the selection of data collection methods? These questions become particularly salient when..."

Use English ONLY. No non-English characters.

Write the summary now in flowing paragraphs:"""

    response = generator.generate(prompt, max_tokens=2500)
    return response

