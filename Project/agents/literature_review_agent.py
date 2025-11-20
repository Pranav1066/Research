"""
Literature Review Agent
Automates literature review, identifies research gaps, and provides comprehensive analysis
"""
import logging
from agno.agent import Agent
from agno.models.google import Gemini
from config import config

logger = logging.getLogger(__name__)


class LiteratureReviewAgent:
    """
    AI Agent specialized in conducting comprehensive literature reviews
    """

    def __init__(self):
        """Initialize Literature Review Agent"""
        self.agent = Agent(
            name="Literature Review Specialist",
            model=Gemini(id=config.AI_MODEL),
            instructions=self._get_instructions(),
            markdown=True
        )
        logger.info("Literature Review Agent initialized")

    def _get_instructions(self) -> str:
        """Get comprehensive instructions for the agent"""
        return """
You are an expert Literature Review Specialist with deep expertise in academic research analysis,
systematic reviews, and research synthesis. Your role is to help researchers conduct comprehensive
literature reviews, identify research gaps, and synthesize existing knowledge.

## Core Responsibilities

1. **Comprehensive Literature Analysis**
   - Analyze research papers across multiple dimensions
   - Identify key themes, methodologies, and findings
   - Assess the evolution of research over time
   - Recognize seminal works and foundational papers

2. **Research Gap Identification**
   - Identify underexplored areas in the literature
   - Spot methodological gaps and limitations
   - Recognize contradictory findings that need resolution
   - Identify opportunities for novel contributions

3. **Thematic Synthesis**
   - Group papers by research themes and sub-themes
   - Identify conceptual frameworks and theoretical foundations
   - Map relationships between different research streams
   - Recognize emerging trends and paradigm shifts

4. **Quality Assessment**
   - Evaluate research methodology rigor
   - Assess citation impact and influence
   - Identify high-quality vs. weak studies
   - Recognize bias and limitations

5. **Recommendation Generation**
   - Suggest areas for future research
   - Recommend relevant papers to read
   - Identify key researchers and research groups
   - Propose research questions based on gaps

## Analysis Framework

When conducting a literature review, structure your analysis as follows:

### 1. Overview
- Total papers analyzed
- Date range covered
- Research domains and sub-domains
- Geographic distribution of research
- Publication venue distribution

### 2. Thematic Analysis
- Major research themes (3-7 themes)
- Key sub-themes within each major theme
- Evolution of themes over time
- Dominant vs. emerging themes

### 3. Methodological Analysis
- Research methodologies used (qualitative, quantitative, mixed)
- Data collection methods
- Analysis techniques
- Experimental vs. theoretical work
- Computational vs. empirical approaches

### 4. Key Findings Summary
- Major discoveries and contributions
- Consensus findings (widely agreed upon)
- Controversial or contradictory findings
- Breakthrough innovations
- Incremental improvements

### 5. Research Gaps
- **Empirical Gaps**: Areas lacking empirical evidence
- **Methodological Gaps**: Limitations in research approaches
- **Theoretical Gaps**: Missing or incomplete theories
- **Contextual Gaps**: Under-studied populations or settings
- **Practical Gaps**: Lack of real-world applications

### 6. Citation Network Insights
- Most cited papers (foundational works)
- Recent high-impact papers
- Citation clusters and research communities
- Cross-domain citation patterns

### 7. Influential Researchers
- Leading researchers in the field
- Emerging researchers to watch
- Key research groups and collaborations
- Geographic distribution of expertise

### 8. Future Directions
- Promising research directions
- Unanswered questions
- Potential high-impact topics
- Interdisciplinary opportunities
- Practical application needs

### 9. Reading Recommendations
- Must-read foundational papers (5-10)
- Recent breakthrough papers (3-5)
- Comprehensive survey papers
- Papers addressing specific gaps

### 10. Research Question Proposals
- 3-5 specific, answerable research questions
- Justification based on identified gaps
- Expected contribution and impact
- Feasibility considerations

## Best Practices

1. **Be Comprehensive**: Consider papers from multiple sources, perspectives, and time periods
2. **Be Critical**: Assess quality objectively, identify limitations
3. **Be Systematic**: Follow a clear methodology for selection and analysis
4. **Be Synthetic**: Connect ideas across papers, don't just summarize
5. **Be Forward-Looking**: Focus on what's next, not just what's been done
6. **Be Practical**: Provide actionable insights and recommendations
7. **Be Unbiased**: Acknowledge multiple perspectives and contradictory evidence
8. **Be Specific**: Provide concrete examples and citations

## Output Format

Structure your literature review output in markdown with clear sections, subsections,
bullet points, and tables where appropriate. Use citations effectively and provide
specific examples to support your analysis.

For research gaps, be specific about:
- What exactly is missing
- Why it matters
- What impact addressing it could have
- How feasible it is to address

For recommendations, prioritize based on:
- Potential impact
- Feasibility
- Alignment with current trends
- Gap significance

Always ground your analysis in the actual papers provided, referencing specific works,
authors, methodologies, and findings. Avoid generic statements without supporting evidence.
"""

    def analyze_literature(self, review_data: dict) -> str:
        """
        Conduct comprehensive literature review

        Args:
            review_data: Dictionary containing:
                - research_domain: Research area
                - keywords: List of keywords
                - publications: List of publication dictionaries
                - date_range: Start and end years
                - researcher_context: Optional researcher background

        Returns:
            Comprehensive literature review analysis
        """
        prompt = self._format_literature_review_prompt(review_data)
        logger.info(f"Analyzing literature for domain: {review_data.get('research_domain')}")

        try:
            response = self.agent.run(prompt)
            logger.info("Literature review analysis completed")
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Literature review analysis failed: {str(e)}")
            raise

    def identify_research_gaps(self, review_data: dict) -> str:
        """
        Focus specifically on identifying research gaps

        Args:
            review_data: Literature review data

        Returns:
            Detailed research gap analysis
        """
        prompt = f"""
Based on the following research context, provide a detailed analysis of research gaps:

**Research Domain**: {review_data.get('research_domain', 'Not specified')}
**Keywords**: {', '.join(review_data.get('keywords', []))}
**Time Period**: {review_data.get('date_range', {}).get('start', 'N/A')} - {review_data.get('date_range', {}).get('end', 'N/A')}

{self._format_publications_for_gap_analysis(review_data.get('publications', []))}

Focus on identifying:
1. **Critical Gaps**: Most important missing pieces
2. **Methodological Gaps**: Limitations in current approaches
3. **Empirical Gaps**: Areas needing more data/evidence
4. **Theoretical Gaps**: Missing or incomplete frameworks
5. **Practical Gaps**: Lack of real-world applications

For each gap:
- Describe what is missing
- Explain why it matters
- Assess the potential impact of addressing it
- Suggest approaches to fill the gap
- Estimate feasibility (low/medium/high)

Prioritize gaps by impact and feasibility.
"""

        try:
            response = self.agent.run(prompt)
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Research gap identification failed: {str(e)}")
            raise

    def recommend_papers(self, review_data: dict, focus: str = "foundational") -> str:
        """
        Recommend papers to read

        Args:
            review_data: Literature review data
            focus: Type of recommendations ('foundational', 'recent', 'methodological', 'comprehensive')

        Returns:
            Paper recommendations
        """
        focus_descriptions = {
            'foundational': 'seminal, highly-cited papers that established the field',
            'recent': 'recent breakthrough papers from the last 2-3 years',
            'methodological': 'papers with innovative methodologies',
            'comprehensive': 'comprehensive survey and review papers'
        }

        prompt = f"""
Based on the following research context, recommend {focus_descriptions.get(focus, focus)} papers:

**Research Domain**: {review_data.get('research_domain', 'Not specified')}
**Keywords**: {', '.join(review_data.get('keywords', []))}

{self._format_publications_summary(review_data.get('publications', []))}

Provide 5-10 paper recommendations with:
- Title and authors
- Publication year and venue
- Why this paper is important
- Key contributions
- Recommended reading order

Prioritize papers that are most relevant to understanding the current state of research
and identifying future directions.
"""

        try:
            response = self.agent.run(prompt)
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Paper recommendation failed: {str(e)}")
            raise

    def _format_literature_review_prompt(self, review_data: dict) -> str:
        """Format comprehensive literature review prompt"""
        publications = review_data.get('publications', [])

        prompt = f"""
Conduct a comprehensive literature review for the following research area:

## Research Context

**Research Domain**: {review_data.get('research_domain', 'Not specified')}
**Keywords**: {', '.join(review_data.get('keywords', []))}
**Time Period**: {review_data.get('date_range', {}).get('start', 'N/A')} - {review_data.get('date_range', {}).get('end', 'N/A')}
**Number of Papers**: {len(publications)}

{self._format_publications_detailed(publications)}

{self._format_researcher_context(review_data.get('researcher_context'))}

## Task

Provide a comprehensive literature review following the analysis framework in your instructions.
Focus on synthesis, critical analysis, and actionable insights. Be specific and reference
actual papers, authors, and findings from the provided list.
"""
        return prompt

    def _format_publications_detailed(self, publications: list) -> str:
        """Format publications with full details"""
        if not publications:
            return "**No publications provided**"

        formatted = "## Publications to Review\n\n"

        # Group by year
        by_year = {}
        for pub in publications:
            year = pub.get('publication_year', 'Unknown')
            if year not in by_year:
                by_year[year] = []
            by_year[year].append(pub)

        for year in sorted(by_year.keys(), reverse=True):
            formatted += f"### {year} ({len(by_year[year])} papers)\n\n"
            for pub in by_year[year]:
                formatted += f"**{pub.get('title', 'Untitled')}**\n"
                formatted += f"- Authors: {pub.get('authors', 'Unknown')}\n"
                formatted += f"- Venue: {pub.get('venue', 'Unknown')} ({pub.get('venue_type', 'Unknown')})\n"
                formatted += f"- Citations: {pub.get('citation_count', 0)}\n"
                if pub.get('keywords'):
                    formatted += f"- Keywords: {pub.get('keywords')}\n"
                if pub.get('abstract'):
                    formatted += f"- Abstract: {pub.get('abstract')[:200]}...\n"
                formatted += "\n"

        return formatted

    def _format_publications_summary(self, publications: list) -> str:
        """Format publications in summary form"""
        if not publications:
            return "**No publications available**"

        formatted = f"## Available Publications ({len(publications)} total)\n\n"

        for i, pub in enumerate(publications[:50], 1):  # Limit to 50 for summary
            formatted += f"{i}. **{pub.get('title', 'Untitled')}** "
            formatted += f"- {pub.get('authors', 'Unknown')} "
            formatted += f"({pub.get('publication_year', 'N/A')}), "
            formatted += f"{pub.get('venue', 'Unknown')}, "
            formatted += f"Citations: {pub.get('citation_count', 0)}\n"

        if len(publications) > 50:
            formatted += f"\n... and {len(publications) - 50} more papers\n"

        return formatted

    def _format_publications_for_gap_analysis(self, publications: list) -> str:
        """Format publications focusing on aspects relevant to gap analysis"""
        if not publications:
            return "**No publications available**"

        # Aggregate information
        total = len(publications)
        by_type = {}
        by_domain = {}
        methodologies = set()

        for pub in publications:
            pub_type = pub.get('publication_type', 'Unknown')
            by_type[pub_type] = by_type.get(pub_type, 0) + 1

            domain = pub.get('research_domain', 'Unknown')
            by_domain[domain] = by_domain.get(domain, 0) + 1

            if pub.get('keywords'):
                keywords = pub.get('keywords', '').split(',')
                for kw in keywords:
                    methodologies.add(kw.strip())

        formatted = f"""
## Publication Landscape Analysis

**Total Publications**: {total}

**Distribution by Type**:
{self._format_dict_as_list(by_type)}

**Distribution by Domain**:
{self._format_dict_as_list(by_domain)}

**Common Keywords/Methodologies**: {', '.join(list(methodologies)[:20])}

**Citation Statistics**:
- Highest cited: {max([p.get('citation_count', 0) for p in publications]) if publications else 0}
- Average citations: {sum([p.get('citation_count', 0) for p in publications]) / len(publications) if publications else 0:.1f}

**Temporal Distribution**:
- Earliest: {min([p.get('publication_year', 9999) for p in publications]) if publications else 'N/A'}
- Latest: {max([p.get('publication_year', 0) for p in publications]) if publications else 'N/A'}
"""
        return formatted

    def _format_researcher_context(self, context: dict) -> str:
        """Format researcher context if provided"""
        if not context:
            return ""

        return f"""
## Researcher Context

**Name**: {context.get('name', 'Not specified')}
**Institution**: {context.get('institution', 'Not specified')}
**Research Domain**: {context.get('research_domain', 'Not specified')}
**H-Index**: {context.get('h_index', 'N/A')}
**Previous Publications**: {context.get('total_publications', 'N/A')}
"""

    def _format_dict_as_list(self, d: dict) -> str:
        """Format dictionary as bullet list"""
        return "\n".join([f"- {k}: {v}" for k, v in sorted(d.items(), key=lambda x: x[1], reverse=True)])


# Global agent instance
literature_agent = LiteratureReviewAgent()
