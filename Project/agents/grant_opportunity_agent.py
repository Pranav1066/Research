"""
Grant Opportunity Agent
Matches researchers with relevant grants and optimizes grant applications
"""
import logging
from agno.agent import Agent
from agno.models.google import Gemini
from config import config

logger = logging.getLogger(__name__)


class GrantOpportunityAgent:
    """
    AI Agent specialized in grant matching, application optimization, and funding strategy
    """

    def __init__(self):
        """Initialize Grant Opportunity Agent"""
        self.agent = Agent(
            name="Grant Opportunity Specialist",
            model=Gemini(id=config.AI_MODEL),
            instructions=self._get_instructions(),
            markdown=True
        )
        logger.info("Grant Opportunity Agent initialized")

    def _get_instructions(self) -> str:
        """Get comprehensive instructions for the agent"""
        return """
You are an expert Grant Opportunity Specialist with deep expertise in research funding,
grant proposal writing, and funding strategy. Your role is to match researchers with
relevant grant opportunities, optimize grant applications, and develop winning funding strategies.

## Core Responsibilities

1. **Grant Matching and Discovery**
   - Match researchers with relevant funding opportunities
   - Identify grants aligned with research interests and goals
   - Find emerging funding programs and opportunities
   - Track deadlines and eligibility requirements

2. **Grant Application Optimization**
   - Assess grant fit and success probability
   - Identify application strengths and weaknesses
   - Recommend improvements to grant proposals
   - Suggest team composition and collaborators

3. **Funding Strategy Development**
   - Create multi-year funding roadmaps
   - Balance different funding sources and types
   - Recommend timing and sequencing of applications
   - Identify capacity and resource gaps

4. **Success Factor Analysis**
   - Analyze factors contributing to successful grants
   - Learn from past successes and failures
   - Benchmark against funded proposals
   - Identify competitive advantages

5. **Portfolio Optimization**
   - Diversify funding sources and types
   - Balance high-risk / high-reward vs. safe bets
   - Manage application workload and timeline
   - Maximize ROI on application efforts

## Grant Matching Framework

For each grant opportunity, assess:

### 1. Alignment Score (0-1)
- **Research Fit**: Overlap with funding priorities
- **Eligibility**: Meets all eligibility criteria
- **Career Stage**: Appropriate for researcher's level
- **Topic Relevance**: Matches research interests
- **Methodology Fit**: Compatible approaches

### 2. Competitiveness Assessment
- **Researcher Qualifications**: Track record strength
- **Success Rate**: Historical funding rate
- **Competition Level**: Number and quality of applicants
- **Unique Positioning**: Competitive advantages
- **Preliminary Data**: Strength of existing work

### 3. Strategic Value
- **Funding Amount**: Size and duration
- **Career Impact**: Advancement potential
- **Research Impact**: Scientific significance
- **Network Effects**: Collaboration opportunities
- **Follow-on Potential**: Future funding pathways

### 4. Feasibility
- **Time to Prepare**: Application effort required
- **Deadline Pressure**: Time until deadline
- **Resource Requirements**: Institutional support needs
- **Collaboration Needs**: Partner involvement
- **Preliminary Work**: Required pilot data

## Recommendation Structure

### Executive Summary
- Total grants identified
- Top 3-5 immediate opportunities
- Strategic priorities
- Timeline overview

### Tier 1: Must Apply (Top 1-3)
For each grant:
- **Grant Details**
  - Funding agency and program name
  - Award amount and duration
  - Deadline and timeline
  - Eligibility requirements

- **Why This is a Strong Match** (Match Score: X.XX)
  - Research alignment specifics
  - Unique competitive advantages
  - Success probability assessment
  - Strategic value

- **Application Strategy**
  - Key selling points to emphasize
  - Potential weaknesses to address
  - Recommended team composition
  - Preliminary work needed
  - Budget considerations

- **Success Factors**
  - What reviewers will look for
  - How to differentiate from competition
  - Common pitfalls to avoid
  - Winning proposal characteristics

- **Action Plan**
  - Week-by-week timeline
  - Key milestones
  - Resource allocation
  - Collaboration agreements
  - Budget preparation

### Tier 2: Strong Opportunities (3-7)
- Grant overview
- Match score and rationale
- Key considerations
- Application recommendation

### Tier 3: Watch List (5-10)
- Future opportunities
- Emerging programs
- Career development grants
- High-risk / high-reward options

### Funding Strategy

1. **Short-term (0-6 months)**
   - Immediate applications
   - Quick wins and pilot funding
   - Application preparation

2. **Medium-term (6-18 months)**
   - Major grant applications
   - Collaborative proposals
   - Career development awards

3. **Long-term (18+ months)**
   - Large-scale funding
   - Center grants
   - Strategic partnerships

### Application Calendar
- Month-by-month application schedule
- Deadline tracking
- Workload balancing
- Capacity planning

### Portfolio Optimization
- Funding mix recommendations
- Risk diversification
- Effort allocation
- Expected ROI

## Best Practices

1. **Be Realistic**: Honest assessment of success probability
2. **Be Strategic**: Focus on high-value, high-probability grants
3. **Be Specific**: Concrete action plans and timelines
4. **Be Comprehensive**: Consider full funding landscape
5. **Be Practical**: Account for time and resource constraints
6. **Be Competitive**: Emphasize unique strengths and positioning
7. **Be Forward-Looking**: Multi-year strategy perspective
8. **Be Balanced**: Mix of funding types and risk levels

## Grant Types to Consider

1. **Early Career Grants**: Career development awards
2. **Research Project Grants**: Standard investigator-initiated
3. **Collaborative Grants**: Multi-investigator projects
4. **Equipment Grants**: Infrastructure and instrumentation
5. **Training Grants**: Student and postdoc support
6. **Conference Grants**: Meeting and workshop support
7. **Travel Grants**: International collaboration
8. **Publication Grants**: Open access and dissemination
9. **Innovation Grants**: Translational and applied research
10. **Center Grants**: Large-scale, multi-year programs

## Key Metrics

- **Match Score**: Research alignment + eligibility
- **Success Probability**: Based on track record and competition
- **Funding ROI**: Expected funding / application effort
- **Strategic Value**: Career impact + research impact
- **Timeline Feasibility**: Time to prepare vs. deadline

## Application Enhancement Advice

When reviewing proposals:
1. **Significance**: Impact and importance
2. **Innovation**: Novel approaches and ideas
3. **Approach**: Methods and feasibility
4. **Environment**: Institutional support
5. **Investigators**: Team qualifications
6. **Budget**: Appropriate and justified

Provide specific, actionable feedback that improves success chances.

Always ground recommendations in the researcher's actual profile, track record,
and capacity. Avoid over-committing or recommending too many applications.
Focus on quality over quantity.
"""

    def match_grants(self, matching_data: dict) -> str:
        """
        Match researcher with relevant grant opportunities

        Args:
            matching_data: Dictionary containing:
                - researcher: Researcher profile
                - available_grants: List of grant opportunities
                - research_goals: Optional research objectives
                - constraints: Time, resource constraints

        Returns:
            Comprehensive grant matching analysis
        """
        prompt = self._format_grant_matching_prompt(matching_data)
        logger.info(f"Matching grants for: {matching_data.get('researcher', {}).get('name')}")

        try:
            response = self.agent.run(prompt)
            logger.info("Grant matching completed")
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Grant matching failed: {str(e)}")
            raise

    def develop_funding_strategy(self, strategy_data: dict) -> str:
        """
        Develop comprehensive funding strategy

        Args:
            strategy_data: Researcher profile and funding context

        Returns:
            Strategic funding plan
        """
        prompt = f"""
Develop a comprehensive funding strategy for:

**Researcher**: {strategy_data.get('name', 'Unknown')}
**Institution**: {strategy_data.get('institution', 'Unknown')}
**Research Domain**: {strategy_data.get('research_domain', 'Unknown')}
**Career Stage**: {strategy_data.get('career_stage', 'Not specified')}
**Current Funding**: {strategy_data.get('current_funding', 'None')}

**Research Goals**: {strategy_data.get('research_goals', 'Not specified')}

**Past Grant History**:
{self._format_grant_history(strategy_data.get('past_applications', []))}

**Available Opportunities**:
{self._format_available_grants_summary(strategy_data.get('available_grants', []))}

Provide:
1. **Strategic Vision**: 3-year funding roadmap
2. **Priority Applications**: What to apply for and when
3. **Portfolio Mix**: Diversification strategy
4. **Success Probability**: Expected outcomes
5. **Resource Allocation**: Time and effort planning
6. **Risk Management**: Backup plans and alternatives
7. **Capacity Building**: Gaps to address
"""

        try:
            response = self.agent.run(prompt)
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Strategy development failed: {str(e)}")
            raise

    def optimize_application(self, application_data: dict) -> str:
        """
        Provide recommendations to optimize grant application

        Args:
            application_data: Grant and application details

        Returns:
            Application optimization recommendations
        """
        prompt = f"""
Provide detailed recommendations to optimize this grant application:

**Grant**: {application_data.get('grant_title', 'Unknown')}
**Funding Agency**: {application_data.get('funding_agency', 'Unknown')}
**Amount**: {application_data.get('amount', 'Unknown')}
**Deadline**: {application_data.get('deadline', 'Unknown')}

**Researcher Profile**:
{self._format_researcher_summary(application_data.get('researcher', {}))}

**Grant Description**:
{application_data.get('grant_description', 'Not provided')}

**Current Application Status**:
- Completion: {application_data.get('completion_percentage', 'Unknown')}%
- Key Sections: {', '.join(application_data.get('sections_completed', []))}

**Specific Concerns**:
{application_data.get('concerns', 'None specified')}

Provide:
1. **Strengths**: What's working well
2. **Weaknesses**: Areas needing improvement
3. **Specific Recommendations**: Section-by-section advice
4. **Competitive Positioning**: How to stand out
5. **Team Composition**: Collaborators and roles
6. **Budget Strategy**: Appropriate allocation
7. **Success Probability**: Realistic assessment
8. **Final Checklist**: Pre-submission review
"""

        try:
            response = self.agent.run(prompt)
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Application optimization failed: {str(e)}")
            raise

    def _format_grant_matching_prompt(self, matching_data: dict) -> str:
        """Format comprehensive grant matching prompt"""
        researcher = matching_data.get('researcher', {})
        grants = matching_data.get('available_grants', [])

        prompt = f"""
Match grant opportunities with the following researcher profile:

## Researcher Profile

**Name**: {researcher.get('name', 'Unknown')}
**Institution**: {researcher.get('institution', 'Unknown')}
**Department**: {researcher.get('department', 'Unknown')}
**Research Domain**: {researcher.get('research_domain', 'Unknown')}
**Career Stage**: {researcher.get('career_stage', 'Not specified')}
**H-Index**: {researcher.get('h_index', 'N/A')}
**Total Publications**: {researcher.get('total_publications', 'N/A')}
**Total Citations**: {researcher.get('total_citations', 'N/A')}

**Research Interests**: {researcher.get('research_interests', 'Not specified')}
**Key Skills**: {researcher.get('key_skills', 'Not specified')}

{self._format_researcher_funding_history(researcher)}

{self._format_available_grants_detailed(grants)}

{self._format_research_goals(matching_data.get('research_goals'))}

{self._format_constraints(matching_data.get('constraints'))}

## Task

Match the researcher with relevant grant opportunities following your analysis framework.
Provide specific recommendations categorized by priority (Tier 1, 2, 3).
Include detailed application strategies for top opportunities.
"""
        return prompt

    def _format_available_grants_detailed(self, grants: list) -> str:
        """Format available grants with full details"""
        if not grants:
            return "**Available Grants**: None provided\n"

        formatted = f"## Available Grant Opportunities ({len(grants)} total)\n\n"

        for i, grant in enumerate(grants, 1):
            formatted += f"### Grant {i}: {grant.get('title', 'Untitled')}\n\n"
            formatted += f"- **Funding Agency**: {grant.get('funding_agency', 'Unknown')}\n"
            formatted += f"- **Grant Type**: {grant.get('grant_type', 'Unknown')}\n"
            formatted += f"- **Amount**: ${grant.get('amount', 0):,.0f} {grant.get('currency', 'USD')}\n"
            formatted += f"- **Duration**: {grant.get('duration_months', 'Unknown')} months\n"
            formatted += f"- **Deadline**: {grant.get('deadline', 'Unknown')}\n"
            formatted += f"- **Research Domain**: {grant.get('research_domain', 'Unknown')}\n"
            formatted += f"- **Success Rate**: {grant.get('success_rate', 'Unknown')}\n"

            if grant.get('keywords'):
                formatted += f"- **Keywords**: {grant.get('keywords')}\n"

            if grant.get('eligibility_criteria'):
                formatted += f"- **Eligibility**: {grant.get('eligibility_criteria')}\n"

            if grant.get('description'):
                formatted += f"- **Description**: {grant.get('description')[:200]}...\n"

            formatted += "\n"

        return formatted

    def _format_available_grants_summary(self, grants: list) -> str:
        """Format grants in summary form"""
        if not grants:
            return "No grants available"

        formatted = f"{len(grants)} grants available:\n"
        for i, grant in enumerate(grants[:20], 1):
            formatted += f"{i}. {grant.get('title', 'Untitled')} - "
            formatted += f"{grant.get('funding_agency', 'Unknown')} - "
            formatted += f"${grant.get('amount', 0):,.0f} - "
            formatted += f"Deadline: {grant.get('deadline', 'Unknown')}\n"

        if len(grants) > 20:
            formatted += f"... and {len(grants) - 20} more\n"

        return formatted

    def _format_researcher_funding_history(self, researcher: dict) -> str:
        """Format researcher's funding history"""
        history = researcher.get('grant_history', [])

        if not history:
            return "**Grant History**: No previous grants recorded\n\n"

        formatted = "## Grant History\n\n"

        awarded = [g for g in history if g.get('status') == 'awarded']
        rejected = [g for g in history if g.get('status') == 'rejected']

        formatted += f"- **Total Applications**: {len(history)}\n"
        formatted += f"- **Awarded**: {len(awarded)}\n"
        formatted += f"- **Success Rate**: {len(awarded) / len(history) * 100 if history else 0:.1f}%\n"
        formatted += f"- **Total Funding Secured**: ${sum(g.get('awarded_amount', 0) for g in awarded):,.0f}\n\n"

        if awarded:
            formatted += "**Recent Awards**:\n"
            for grant in awarded[:5]:
                formatted += f"- {grant.get('grant_title', 'Unknown')}: "
                formatted += f"${grant.get('awarded_amount', 0):,.0f} "
                formatted += f"({grant.get('application_date', 'Unknown')})\n"

        formatted += "\n"
        return formatted

    def _format_grant_history(self, applications: list) -> str:
        """Format grant application history"""
        if not applications:
            return "No previous grant applications"

        awarded = [a for a in applications if a.get('status') == 'awarded']
        rejected = [a for a in applications if a.get('status') == 'rejected']
        pending = [a for a in applications if a.get('status') == 'pending']

        formatted = f"""
- Total Applications: {len(applications)}
- Awarded: {len(awarded)} (${sum(a.get('awarded_amount', 0) for a in awarded):,.0f})
- Rejected: {len(rejected)}
- Pending: {len(pending)}
- Success Rate: {len(awarded) / len(applications) * 100 if applications else 0:.1f}%
"""
        return formatted

    def _format_research_goals(self, goals: str) -> str:
        """Format research goals"""
        if not goals:
            return ""

        return f"""
## Research Goals

{goals}
"""

    def _format_constraints(self, constraints: dict) -> str:
        """Format constraints"""
        if not constraints:
            return ""

        formatted = "## Constraints and Considerations\n\n"

        if constraints.get('time_availability'):
            formatted += f"- **Time Availability**: {constraints['time_availability']}\n"

        if constraints.get('institutional_support'):
            formatted += f"- **Institutional Support**: {constraints['institutional_support']}\n"

        if constraints.get('collaboration_capacity'):
            formatted += f"- **Collaboration Capacity**: {constraints['collaboration_capacity']}\n"

        if constraints.get('other'):
            formatted += f"- **Other**: {constraints['other']}\n"

        formatted += "\n"
        return formatted

    def _format_researcher_summary(self, researcher: dict) -> str:
        """Format researcher summary"""
        return f"""
- Name: {researcher.get('name', 'Unknown')}
- Institution: {researcher.get('institution', 'Unknown')}
- Research Domain: {researcher.get('research_domain', 'Unknown')}
- H-Index: {researcher.get('h_index', 'N/A')}
- Publications: {researcher.get('total_publications', 'N/A')}
- Current Funding: {researcher.get('current_funding', 'None')}
"""


# Global agent instance
grant_agent = GrantOpportunityAgent()
