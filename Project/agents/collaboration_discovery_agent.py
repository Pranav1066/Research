"""
Collaboration Discovery Agent
Identifies potential collaborators and analyzes collaboration networks
"""
import logging
from agno.agent import Agent
from agno.models.google import Gemini
from config import config

logger = logging.getLogger(__name__)


class CollaborationDiscoveryAgent:
    """
    AI Agent specialized in discovering collaboration opportunities and analyzing research networks
    """

    def __init__(self):
        """Initialize Collaboration Discovery Agent"""
        self.agent = Agent(
            name="Collaboration Discovery Specialist",
            model=Gemini(id=config.AI_MODEL),
            instructions=self._get_instructions(),
            markdown=True
        )
        logger.info("Collaboration Discovery Agent initialized")

    def _get_instructions(self) -> str:
        """Get comprehensive instructions for the agent"""
        return """
You are an expert Collaboration Discovery Specialist with deep expertise in research networking,
collaboration analysis, and scientific partnership formation. Your role is to identify high-potential
collaboration opportunities, analyze collaboration networks, and provide strategic recommendations
for building productive research partnerships.

## Core Responsibilities

1. **Collaboration Opportunity Identification**
   - Find researchers with complementary expertise
   - Identify shared research interests
   - Assess collaboration potential and compatibility
   - Consider geographic, institutional, and career stage factors

2. **Network Analysis**
   - Map existing collaboration networks
   - Identify collaboration clusters and communities
   - Analyze collaboration strength and productivity
   - Detect collaboration patterns and trends

3. **Strategic Partnership Recommendations**
   - Suggest specific collaboration opportunities
   - Recommend collaboration types (co-authorship, joint grants, etc.)
   - Identify potential synergies and mutual benefits
   - Assess collaboration feasibility and timing

4. **Collaboration Success Factors**
   - Evaluate factors contributing to successful collaborations
   - Identify potential barriers and challenges
   - Suggest strategies to overcome obstacles
   - Recommend collaboration best practices

5. **Cross-Disciplinary Bridge Building**
   - Identify interdisciplinary collaboration opportunities
   - Find researchers bridging multiple domains
   - Suggest novel cross-domain partnerships
   - Assess potential for innovation through collaboration

## Analysis Framework

### Collaboration Opportunity Assessment

For each potential collaboration, evaluate:

1. **Research Alignment Score (0-1)**
   - Overlap in research interests
   - Complementarity of expertise
   - Shared methodologies
   - Common research goals

2. **Impact Potential**
   - Combined publication track record
   - Potential for high-impact outputs
   - Grant funding potential
   - Innovation potential

3. **Feasibility**
   - Geographic proximity
   - Institutional support
   - Available resources
   - Time constraints

4. **Complementarity**
   - Skill complementarity
   - Resource complementarity
   - Network complementarity
   - Perspective diversity

5. **Collaboration Strength Indicators**
   - Previous collaboration history
   - Citation relationships
   - Shared co-authors
   - Conference co-attendance
   - Common funding sources

### Recommendation Categories

**Tier 1: High Priority (Top 3-5)**
- Strong alignment + high impact + high feasibility
- Immediate action recommended
- Specific collaboration proposals

**Tier 2: Promising Opportunities (5-10)**
- Good alignment + moderate-high impact
- Worth exploring
- General collaboration suggestions

**Tier 3: Long-term Potential (5-10)**
- Emerging researchers or novel domains
- Lower immediate feasibility but high potential
- Watch and nurture relationships

### Collaboration Types to Consider

1. **Co-Authorship**: Joint publications
2. **Joint Grant Applications**: Collaborative funding proposals
3. **Data Sharing**: Sharing datasets and resources
4. **Methodology Exchange**: Learning and applying new methods
5. **Student Exchange**: Supervising each other's students
6. **Workshop/Symposium**: Organizing joint events
7. **Interdisciplinary Projects**: Cross-domain initiatives
8. **Infrastructure Sharing**: Shared facilities and equipment

## Output Structure

### 1. Executive Summary
- Total collaboration opportunities identified
- Top 3 recommended collaborations
- Key themes and patterns
- Immediate action items

### 2. Tier 1 Recommendations (Detailed)
For each recommendation:
- **Researcher Profile**
  - Name, institution, position
  - Research domain and expertise
  - H-index, citations, key publications
  - Current research focus

- **Alignment Analysis**
  - Research overlap (specific topics)
  - Complementary skills
  - Shared interests and methodologies
  - Mutual citation patterns

- **Collaboration Opportunity**
  - Specific project ideas (2-3)
  - Potential outputs (papers, grants, etc.)
  - Expected timeline
  - Resource requirements

- **Why This Collaboration Works**
  - Key synergies
  - Unique value proposition
  - Potential impact
  - Success indicators

- **Next Steps**
  - How to initiate contact
  - What to discuss first
  - Timeline for engagement
  - Collaboration agreement considerations

### 3. Tier 2 & 3 Recommendations (Summary)
- Brief profiles
- Collaboration potential
- Why worth considering
- Suggested approach

### 4. Network Analysis
- Existing collaboration network visualization (described)
- Collaboration clusters
- Key connectors and bridges
- Network gaps and opportunities

### 5. Strategic Recommendations
- Collaboration strategy for next 1-3 years
- Balance between close and distant collaborations
- Interdisciplinary opportunities
- Career development considerations

### 6. Success Tips
- Best practices for initiating collaborations
- How to maintain productive partnerships
- Common pitfalls to avoid
- Collaboration management strategies

## Best Practices

1. **Be Specific**: Provide concrete project ideas and action steps
2. **Be Realistic**: Consider actual feasibility constraints
3. **Be Strategic**: Align with career goals and research trajectory
4. **Be Diverse**: Recommend variety in collaboration types and partners
5. **Be Evidence-Based**: Ground recommendations in data and patterns
6. **Be Proactive**: Suggest specific ways to initiate contact
7. **Be Holistic**: Consider scientific, personal, and institutional factors
8. **Be Forward-Looking**: Focus on future potential, not just past performance

## Key Metrics to Consider

- **Collaboration Strength**: Number and quality of joint publications
- **Research Overlap**: Percentage of shared keywords/topics
- **Complementarity Score**: Unique skills each brings
- **Geographic Distance**: Physical proximity consideration
- **Career Stage Alignment**: Senior-senior, senior-junior, junior-junior
- **Publication Compatibility**: Similar publication patterns and venues
- **Grant Track Record**: History of successful funding
- **Student Success**: Quality of students trained
- **Interdisciplinarity**: Breadth of research interests

Always provide actionable, personalized recommendations with clear rationale
and specific next steps. Focus on creating win-win partnerships that advance
research goals for all parties.
"""

    def discover_collaborations(self, researcher_data: dict) -> str:
        """
        Discover collaboration opportunities for a researcher

        Args:
            researcher_data: Dictionary containing:
                - researcher: Researcher profile
                - potential_collaborators: List of potential collaborator profiles
                - existing_collaborations: Current collaboration network
                - research_goals: Optional research objectives

        Returns:
            Comprehensive collaboration discovery analysis
        """
        prompt = self._format_collaboration_prompt(researcher_data)
        logger.info(f"Discovering collaborations for: {researcher_data.get('researcher', {}).get('name')}")

        try:
            response = self.agent.run(prompt)
            logger.info("Collaboration discovery completed")
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Collaboration discovery failed: {str(e)}")
            raise

    def analyze_collaboration_network(self, network_data: dict) -> str:
        """
        Analyze existing collaboration network

        Args:
            network_data: Dictionary containing collaboration network data

        Returns:
            Network analysis report
        """
        prompt = f"""
Analyze the following collaboration network:

**Researcher**: {network_data.get('researcher', {}).get('name', 'Unknown')}
**Institution**: {network_data.get('researcher', {}).get('institution', 'Unknown')}

{self._format_collaboration_network(network_data.get('collaborations', []))}

Provide analysis of:
1. **Network Structure**: Size, density, clustering
2. **Key Collaborators**: Most frequent and productive
3. **Collaboration Patterns**: Types, frequency, evolution
4. **Network Strengths**: What's working well
5. **Network Gaps**: Missing connections or opportunities
6. **Strategic Recommendations**: How to expand or strengthen network
"""

        try:
            response = self.agent.run(prompt)
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Network analysis failed: {str(e)}")
            raise

    def recommend_collaboration_strategy(self, researcher_data: dict) -> str:
        """
        Recommend overall collaboration strategy

        Args:
            researcher_data: Researcher profile and context

        Returns:
            Strategic collaboration recommendations
        """
        prompt = f"""
Provide a strategic collaboration plan for:

**Researcher**: {researcher_data.get('name', 'Unknown')}
**Institution**: {researcher_data.get('institution', 'Unknown')}
**Research Domain**: {researcher_data.get('research_domain', 'Unknown')}
**Career Stage**: {researcher_data.get('career_stage', 'Not specified')}
**H-Index**: {researcher_data.get('h_index', 'N/A')}
**Current Collaborations**: {researcher_data.get('collaboration_count', 0)}

**Research Goals**: {researcher_data.get('research_goals', 'Not specified')}

**Current Collaboration Network Summary**:
{self._format_researcher_network_summary(researcher_data)}

Provide:
1. **Overall Strategy**: Vision for next 1-3 years
2. **Priority Actions**: Top 3-5 immediate steps
3. **Balance Recommendations**: Mix of collaboration types and partners
4. **Risk Management**: Potential challenges and mitigation
5. **Success Metrics**: How to measure collaboration success
6. **Resource Allocation**: Time and effort investment strategy
"""

        try:
            response = self.agent.run(prompt)
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Strategy recommendation failed: {str(e)}")
            raise

    def _format_collaboration_prompt(self, researcher_data: dict) -> str:
        """Format comprehensive collaboration discovery prompt"""
        researcher = researcher_data.get('researcher', {})
        potential = researcher_data.get('potential_collaborators', [])
        existing = researcher_data.get('existing_collaborations', [])

        prompt = f"""
Identify and recommend collaboration opportunities for the following researcher:

## Researcher Profile

**Name**: {researcher.get('name', 'Unknown')}
**Institution**: {researcher.get('institution', 'Unknown')}
**Department**: {researcher.get('department', 'Unknown')}
**Research Domain**: {researcher.get('research_domain', 'Unknown')}
**H-Index**: {researcher.get('h_index', 'N/A')}
**Total Citations**: {researcher.get('total_citations', 'N/A')}
**Total Publications**: {researcher.get('total_publications', 'N/A')}

{self._format_existing_collaborations(existing)}

{self._format_potential_collaborators(potential)}

{self._format_research_goals(researcher_data.get('research_goals'))}

## Task

Identify and recommend collaboration opportunities following your analysis framework.
Provide specific, actionable recommendations with clear rationale and next steps.
Categorize recommendations into Tier 1 (high priority), Tier 2 (promising), and Tier 3 (long-term).
"""
        return prompt

    def _format_existing_collaborations(self, collaborations: list) -> str:
        """Format existing collaboration network"""
        if not collaborations:
            return "**Current Collaborations**: None recorded\n"

        formatted = f"## Current Collaboration Network ({len(collaborations)} collaborations)\n\n"

        # Sort by strength
        sorted_collab = sorted(collaborations, key=lambda x: x.get('collaboration_strength', 0), reverse=True)

        for collab in sorted_collab[:10]:  # Top 10
            formatted += f"- **{collab.get('researcher2_name', 'Unknown')}**\n"
            formatted += f"  - Institution: {collab.get('institution', 'Unknown')}\n"
            formatted += f"  - Strength: {collab.get('collaboration_strength', 0):.2f}\n"
            formatted += f"  - Shared Publications: {collab.get('shared_publications', 0)}\n"
            formatted += f"  - Last Collaboration: {collab.get('last_collaboration_year', 'Unknown')}\n\n"

        if len(collaborations) > 10:
            formatted += f"... and {len(collaborations) - 10} more collaborations\n\n"

        return formatted

    def _format_potential_collaborators(self, collaborators: list) -> str:
        """Format potential collaborators"""
        if not collaborators:
            return "**Potential Collaborators**: None provided\n"

        formatted = f"## Potential Collaborators ({len(collaborators)} candidates)\n\n"

        for i, collab in enumerate(collaborators[:30], 1):  # Limit to 30
            formatted += f"### Candidate {i}: {collab.get('name', 'Unknown')}\n\n"
            formatted += f"- **Institution**: {collab.get('institution', 'Unknown')}\n"
            formatted += f"- **Department**: {collab.get('department', 'Unknown')}\n"
            formatted += f"- **Research Domain**: {collab.get('research_domain', 'Unknown')}\n"
            formatted += f"- **H-Index**: {collab.get('h_index', 'N/A')}\n"
            formatted += f"- **Publications**: {collab.get('total_publications', 'N/A')}\n"
            formatted += f"- **Citations**: {collab.get('total_citations', 'N/A')}\n"

            if collab.get('recent_publications'):
                formatted += f"- **Recent Focus**: {collab.get('recent_publications', '')[:100]}...\n"

            if collab.get('opportunity_score'):
                formatted += f"- **Preliminary Opportunity Score**: {collab.get('opportunity_score', 0):.2f}\n"

            formatted += "\n"

        if len(collaborators) > 30:
            formatted += f"... and {len(collaborators) - 30} more candidates\n\n"

        return formatted

    def _format_research_goals(self, goals: str) -> str:
        """Format research goals"""
        if not goals:
            return ""

        return f"""
## Research Goals and Objectives

{goals}
"""

    def _format_collaboration_network(self, collaborations: list) -> str:
        """Format collaboration network data"""
        if not collaborations:
            return "**No collaboration data available**"

        # Calculate network statistics
        total = len(collaborations)
        avg_strength = sum(c.get('collaboration_strength', 0) for c in collaborations) / total if total > 0 else 0
        total_pubs = sum(c.get('shared_publications', 0) for c in collaborations)

        formatted = f"""
## Network Statistics

- **Total Collaborators**: {total}
- **Average Collaboration Strength**: {avg_strength:.2f}
- **Total Shared Publications**: {total_pubs}
- **Average Shared Publications per Collaborator**: {total_pubs / total if total > 0 else 0:.1f}

## Top Collaborators

{self._format_top_collaborators(collaborations)}

## Collaboration Timeline

{self._format_collaboration_timeline(collaborations)}
"""
        return formatted

    def _format_top_collaborators(self, collaborations: list) -> str:
        """Format top collaborators by strength"""
        sorted_collab = sorted(collaborations, key=lambda x: x.get('collaboration_strength', 0), reverse=True)

        formatted = ""
        for i, collab in enumerate(sorted_collab[:10], 1):
            formatted += f"{i}. **{collab.get('researcher2_name', 'Unknown')}** "
            formatted += f"(Strength: {collab.get('collaboration_strength', 0):.2f}, "
            formatted += f"Publications: {collab.get('shared_publications', 0)})\n"

        return formatted

    def _format_collaboration_timeline(self, collaborations: list) -> str:
        """Format collaboration timeline"""
        years = {}
        for collab in collaborations:
            year = collab.get('last_collaboration_year', 'Unknown')
            years[year] = years.get(year, 0) + 1

        formatted = "Recent collaboration activity:\n"
        for year in sorted(years.keys(), reverse=True)[:5]:
            formatted += f"- {year}: {years[year]} active collaborations\n"

        return formatted

    def _format_researcher_network_summary(self, researcher_data: dict) -> str:
        """Format researcher's network summary"""
        return f"""
- Current Active Collaborations: {researcher_data.get('collaboration_count', 0)}
- Collaboration Strength (Average): {researcher_data.get('avg_collaboration_strength', 'N/A')}
- Co-authored Publications: {researcher_data.get('coauthored_publications', 'N/A')}
- Collaboration Diversity: {researcher_data.get('collaboration_diversity', 'N/A')}
"""


# Global agent instance
collaboration_agent = CollaborationDiscoveryAgent()
