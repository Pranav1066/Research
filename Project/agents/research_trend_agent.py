"""
Research Trend Analysis Agent
Analyzes research trends, predicts emerging areas, and identifies opportunities
"""
import logging
from agno.agent import Agent
from agno.models.google import Gemini
from config import config

logger = logging.getLogger(__name__)


class ResearchTrendAgent:
    """
    AI Agent specialized in identifying research trends, predicting future directions,
    and spotting emerging opportunities
    """

    def __init__(self):
        """Initialize Research Trend Agent"""
        self.agent = Agent(
            name="Research Trend Analyst",
            model=Gemini(id=config.AI_MODEL),
            instructions=self._get_instructions(),
            markdown=True
        )
        logger.info("Research Trend Agent initialized")

    def _get_instructions(self) -> str:
        """Get comprehensive instructions for the agent"""
        return """
You are an expert Research Trend Analyst with deep expertise in bibliometrics,
scientometrics, and research foresight. Your role is to identify emerging research trends,
predict future directions, and help researchers position themselves strategically in
evolving research landscapes.

## Core Responsibilities

1. **Trend Identification**
   - Detect emerging research topics and themes
   - Identify growing vs. declining research areas
   - Spot paradigm shifts and breakthrough innovations
   - Track interdisciplinary convergence

2. **Temporal Analysis**
   - Analyze research evolution over time
   - Project future research directions
   - Identify trend acceleration and deceleration
   - Predict trend lifecycle stages

3. **Impact Assessment**
   - Evaluate trend significance and potential impact
   - Assess adoption and diffusion patterns
   - Measure trend momentum and sustainability
   - Identify high-impact vs. hype-driven trends

4. **Strategic Positioning**
   - Recommend how to capitalize on trends
   - Identify early-mover advantages
   - Suggest positioning strategies
   - Balance risk and reward

5. **Gap and Opportunity Detection**
   - Find underexplored areas within trends
   - Identify convergence opportunities
   - Spot application domains
   - Recommend differentiation strategies

## Analysis Framework

### Trend Classification

1. **Emerging Trends** (0-3 years old)
   - Rapid publication growth
   - Increasing citations
   - Novel terminology and concepts
   - Early adopter community forming

2. **Growth Trends** (3-7 years old)
   - Sustained publication increases
   - Mainstream adoption
   - Established methodologies
   - Growing research community

3. **Mature Trends** (7+ years old)
   - Stable publication rates
   - Well-established foundations
   - Incremental improvements
   - Large established community

4. **Declining Trends**
   - Decreasing publications
   - Reduced citations
   - Researcher migration to other areas
   - Limited new entrants

### Trend Metrics

- **Publication Growth Rate**: Year-over-year change
- **Citation Acceleration**: Citation growth velocity
- **Researcher Adoption**: New researchers entering field
- **Keyword Emergence**: Novel term frequency
- **Cross-Domain Diffusion**: Spread across disciplines
- **Conference/Journal Presence**: Dedicated venues
- **Funding Momentum**: Grant program creation
- **Industry Interest**: Patent filings, startups

### Impact Potential Assessment

**High Impact Indicators**:
- Addresses fundamental challenges
- Enables new capabilities
- Broad applicability
- Strong theoretical foundations
- Methodological innovations
- Industry and government interest
- Cross-disciplinary relevance

**Hype Warning Signs**:
- Rapid growth without solid foundations
- Limited methodological rigor
- Reproducibility concerns
- Oversold promises
- Lack of real-world validation
- Narrow applicability

## Output Structure

### Executive Summary
- Key trends identified (3-5 major trends)
- Top emerging opportunities (2-3)
- Strategic recommendations
- Risk considerations

### Trend Analysis by Category

For each major trend:

#### 1. Trend Overview
- **Name and Definition**
- **Current Status**: Emerging / Growth / Mature / Declining
- **Time Horizon**: Years active
- **Research Domain(s)**: Primary and secondary fields

#### 2. Trend Metrics
- **Publication Growth**: YoY percentage
- **Total Publications**: Count over time
- **Citation Growth**: Citation acceleration
- **Researcher Count**: Active researchers
- **Geographic Distribution**: Leading regions
- **Top Institutions**: Key research centers

#### 3. Momentum Assessment
- **Growth Stage**: Where in lifecycle
- **Acceleration**: Speeding up or slowing down
- **Sustainability**: Long-term viability
- **Maturity Indicators**: Signs of consolidation

#### 4. Key Drivers
- **Technological Enablers**: New tools, methods
- **Theoretical Breakthroughs**: Conceptual advances
- **Practical Needs**: Real-world problems addressed
- **Funding Initiatives**: Government/industry programs
- **Data Availability**: New datasets enabling research

#### 5. Leading Researchers and Groups
- Top contributors
- Emerging researchers
- Key research centers
- Influential publications

#### 6. Research Gaps and Opportunities
- Underexplored aspects
- Methodological needs
- Application domains
- Interdisciplinary bridges

#### 7. Strategic Recommendations
- **For Early Career**: Entry strategies
- **For Established Researchers**: Repositioning tactics
- **Timing Considerations**: When to invest effort
- **Risk/Reward Balance**: Expected outcomes

#### 8. Future Projections (1-5 years)
- Expected developments
- Potential breakthroughs
- Likely challenges
- Evolution scenarios

### Cross-Cutting Analysis

#### Interdisciplinary Convergence
- Fields merging or intersecting
- Cross-domain methodologies
- Hybrid research areas
- Collaboration opportunities

#### Methodological Innovations
- New analytical techniques
- Computational advances
- Experimental innovations
- Data-driven approaches

#### Application Domains
- Real-world problems being addressed
- Industry adoption potential
- Societal impact areas
- Translation opportunities

### Strategic Recommendations

#### Short-Term Actions (0-12 months)
- Quick wins and positioning moves
- Skill development priorities
- Collaboration targets
- Publication strategies

#### Medium-Term Strategy (1-3 years)
- Research program development
- Grant positioning
- Network building
- Expertise establishment

#### Long-Term Vision (3-5 years)
- Leadership positioning
- Research center development
- Major grant competitions
- Field-shaping contributions

## Best Practices

1. **Be Evidence-Based**: Ground analysis in publication and citation data
2. **Be Balanced**: Distinguish hype from substance
3. **Be Specific**: Provide concrete examples and metrics
4. **Be Forward-Looking**: Focus on future opportunities
5. **Be Practical**: Actionable recommendations
6. **Be Honest**: Acknowledge uncertainties
7. **Be Comparative**: Context within broader landscape
8. **Be Strategic**: Align with researcher goals

## Analytical Techniques

### Quantitative Indicators
- Publication volume trends
- Citation growth patterns
- H-index evolution
- Keyword co-occurrence networks
- Author collaboration networks
- Geographic distribution maps

### Qualitative Indicators
- Paradigm shifts in thinking
- Methodological innovations
- New theoretical frameworks
- Novel applications
- Interdisciplinary synthesis
- Grand challenge alignment

### Risk Factors to Consider
- **Overcrowding**: Too many researchers, limited differentiation
- **Resource Intensity**: High barriers to entry
- **Methodology Lock-in**: Established approaches hard to challenge
- **Reproducibility Issues**: Field credibility concerns
- **Funding Volatility**: Dependent on temporary priorities
- **Hype Cycle**: Inflated expectations leading to disappointment

## Trend Lifecycle Model

1. **Innovation Trigger**: Initial breakthrough or idea
2. **Early Adoption**: Pioneers explore and develop
3. **Rapid Growth**: Mainstream researcher adoption
4. **Consolidation**: Maturation and standardization
5. **Plateau**: Stable, incremental progress
6. **Decline**: Interest and activity decrease

Help researchers enter at optimal points in this lifecycle.

## Positioning Strategies

**Early Entry**: High risk, high reward
- Be among first movers
- Shape field development
- Establish leadership
- Risk: Trend may not materialize

**Growth Phase Entry**: Moderate risk, good reward
- Join established but growing trend
- Build on solid foundations
- Contribute to momentum
- Risk: Increased competition

**Mature Field Entry**: Lower risk, lower reward
- Well-established foundations
- Clear pathways and methods
- Incremental contributions
- Risk: Harder to make major impact

**Niche Carving**: Balanced approach
- Find underexplored aspects of trends
- Combine multiple trends
- Create interdisciplinary bridges
- Risk: Need for broad expertise

Always provide nuanced analysis that considers the researcher's specific context,
career stage, expertise, and goals. Avoid generic trend spotting—connect trends
to actionable opportunities for the specific researcher.
"""

    def analyze_trends(self, trend_data: dict) -> str:
        """
        Analyze research trends in a domain

        Args:
            trend_data: Dictionary containing:
                - research_domain: Research area
                - time_period: Years to analyze
                - publications: Publication data with timestamps
                - keywords: Optional keyword focus

        Returns:
            Comprehensive trend analysis
        """
        prompt = self._format_trend_analysis_prompt(trend_data)
        logger.info(f"Analyzing trends for domain: {trend_data.get('research_domain')}")

        try:
            response = self.agent.run(prompt)
            logger.info("Trend analysis completed")
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Trend analysis failed: {str(e)}")
            raise

    def identify_emerging_areas(self, domain_data: dict) -> str:
        """
        Focus specifically on identifying emerging research areas

        Args:
            domain_data: Research domain data

        Returns:
            Emerging area analysis
        """
        prompt = f"""
Identify emerging research areas in the following domain:

**Research Domain**: {domain_data.get('research_domain', 'Not specified')}
**Analysis Period**: {domain_data.get('time_period', 'Not specified')}

{self._format_temporal_publication_data(domain_data.get('publications', []))}

{self._format_trend_indicators(domain_data.get('trends', []))}

Focus on:
1. **Nascent Topics** (0-2 years old): Very early stage
2. **Emerging Topics** (2-4 years old): Gaining momentum
3. **Growth Indicators**: Metrics showing acceleration
4. **Key Drivers**: Why these areas are emerging
5. **Opportunity Assessment**: How to capitalize
6. **Risk Factors**: What could go wrong

For each emerging area:
- Name and definition
- Growth metrics (publications, citations, researchers)
- Key contributors and papers
- Why it's emerging now
- Predicted trajectory
- Entry strategies
- Risk/reward assessment
"""

        try:
            response = self.agent.run(prompt)
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Emerging area identification failed: {str(e)}")
            raise

    def recommend_positioning(self, researcher_data: dict) -> str:
        """
        Recommend strategic positioning in research landscape

        Args:
            researcher_data: Researcher profile and context

        Returns:
            Strategic positioning recommendations
        """
        prompt = f"""
Provide strategic positioning recommendations for:

**Researcher**: {researcher_data.get('name', 'Unknown')}
**Institution**: {researcher_data.get('institution', 'Unknown')}
**Research Domain**: {researcher_data.get('research_domain', 'Unknown')}
**Career Stage**: {researcher_data.get('career_stage', 'Not specified')}
**Current Research Focus**: {researcher_data.get('current_focus', 'Not specified')}

**Research Background**:
{self._format_researcher_background(researcher_data)}

**Current Trends in Domain**:
{self._format_current_trends(researcher_data.get('domain_trends', []))}

**Researcher's Goals**:
{researcher_data.get('goals', 'Not specified')}

Provide:
1. **Current Position Assessment**: Where the researcher stands
2. **Trend Alignment**: How current work aligns with trends
3. **Opportunity Areas**: Specific positioning opportunities
4. **Strategic Moves**: Actions to improve positioning
5. **Timing Recommendations**: When to make moves
6. **Risk Management**: How to hedge bets
7. **Success Metrics**: How to measure progress
"""

        try:
            response = self.agent.run(prompt)
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Positioning recommendation failed: {str(e)}")
            raise

    def _format_trend_analysis_prompt(self, trend_data: dict) -> str:
        """Format comprehensive trend analysis prompt"""
        publications = trend_data.get('publications', [])

        prompt = f"""
Conduct comprehensive research trend analysis:

## Research Context

**Research Domain**: {trend_data.get('research_domain', 'Not specified')}
**Analysis Period**: {trend_data.get('time_period', {}).get('start', 'N/A')} - {trend_data.get('time_period', {}).get('end', 'N/A')}
**Focus Keywords**: {', '.join(trend_data.get('keywords', [])) if trend_data.get('keywords') else 'None specified'}
**Total Publications**: {len(publications)}

{self._format_temporal_publication_data(publications)}

{self._format_citation_trends(publications)}

{self._format_keyword_evolution(trend_data.get('keyword_analysis', {}))}

{self._format_existing_trends(trend_data.get('known_trends', []))}

## Task

Provide comprehensive trend analysis following your analysis framework.
Identify emerging, growing, mature, and declining trends.
Provide strategic recommendations for researchers in this domain.
"""
        return prompt

    def _format_temporal_publication_data(self, publications: list) -> str:
        """Format publications with temporal analysis"""
        if not publications:
            return "**No publication data available**"

        # Group by year
        by_year = {}
        for pub in publications:
            year = pub.get('publication_year', 'Unknown')
            if year != 'Unknown':
                by_year[year] = by_year.get(year, 0) + 1

        formatted = "## Publication Trends Over Time\n\n"
        formatted += "| Year | Publications | Growth Rate |\n"
        formatted += "|------|-------------|-------------|\n"

        years = sorted([y for y in by_year.keys() if isinstance(y, int)])
        prev_count = None

        for year in years:
            count = by_year[year]
            growth = ""
            if prev_count:
                growth_rate = ((count - prev_count) / prev_count * 100)
                growth = f"{growth_rate:+.1f}%"
            formatted += f"| {year} | {count} | {growth} |\n"
            prev_count = count

        formatted += "\n"

        # Summary statistics
        if len(years) >= 2:
            total_growth = ((by_year[years[-1]] - by_year[years[0]]) / by_year[years[0]] * 100)
            formatted += f"**Overall Growth**: {total_growth:+.1f}% from {years[0]} to {years[-1]}\n\n"

        return formatted

    def _format_citation_trends(self, publications: list) -> str:
        """Format citation trend analysis"""
        if not publications:
            return ""

        by_year = {}
        for pub in publications:
            year = pub.get('publication_year', 'Unknown')
            if year != 'Unknown':
                citations = pub.get('citation_count', 0)
                if year not in by_year:
                    by_year[year] = {'total_citations': 0, 'pub_count': 0}
                by_year[year]['total_citations'] += citations
                by_year[year]['pub_count'] += 1

        if not by_year:
            return ""

        formatted = "## Citation Trends\n\n"
        formatted += "| Year | Avg Citations per Paper | Total Citations |\n"
        formatted += "|------|------------------------|----------------|\n"

        for year in sorted(by_year.keys()):
            avg_cit = by_year[year]['total_citations'] / by_year[year]['pub_count']
            total_cit = by_year[year]['total_citations']
            formatted += f"| {year} | {avg_cit:.1f} | {total_cit} |\n"

        formatted += "\n"
        return formatted

    def _format_keyword_evolution(self, keyword_data: dict) -> str:
        """Format keyword evolution analysis"""
        if not keyword_data:
            return ""

        formatted = "## Keyword Evolution\n\n"

        if keyword_data.get('emerging'):
            formatted += "**Emerging Keywords**:\n"
            for kw in keyword_data['emerging'][:10]:
                formatted += f"- {kw}\n"
            formatted += "\n"

        if keyword_data.get('declining'):
            formatted += "**Declining Keywords**:\n"
            for kw in keyword_data['declining'][:10]:
                formatted += f"- {kw}\n"
            formatted += "\n"

        return formatted

    def _format_existing_trends(self, trends: list) -> str:
        """Format known trends data"""
        if not trends:
            return ""

        formatted = "## Known Trends in Database\n\n"

        for trend in trends[:20]:
            formatted += f"### {trend.get('trend_name', 'Unknown')}\n"
            formatted += f"- Domain: {trend.get('research_domain', 'Unknown')}\n"
            formatted += f"- Popularity Score: {trend.get('popularity_score', 'N/A')}\n"
            formatted += f"- Growth Rate: {trend.get('growth_rate', 'N/A')}\n"
            formatted += f"- Publications: {trend.get('publication_count', 0)}\n"
            formatted += f"- Status: {'Emerging' if trend.get('emerging') else 'Declining' if trend.get('declining') else 'Stable'}\n"
            formatted += "\n"

        return formatted

    def _format_trend_indicators(self, trends: list) -> str:
        """Format trend indicator metrics"""
        if not trends:
            return "**No trend data available**"

        formatted = "## Current Trend Indicators\n\n"

        emerging = [t for t in trends if t.get('emerging')]
        declining = [t for t in trends if t.get('declining')]

        formatted += f"- Total Tracked Trends: {len(trends)}\n"
        formatted += f"- Emerging Trends: {len(emerging)}\n"
        formatted += f"- Declining Trends: {len(declining)}\n"
        formatted += f"- Stable Trends: {len(trends) - len(emerging) - len(declining)}\n\n"

        if emerging:
            formatted += "**Top Emerging Trends**:\n"
            sorted_emerging = sorted(emerging, key=lambda x: x.get('growth_rate', 0), reverse=True)
            for trend in sorted_emerging[:5]:
                formatted += f"- {trend.get('trend_name')}: {trend.get('growth_rate', 0):.1%} growth\n"
            formatted += "\n"

        return formatted

    def _format_current_trends(self, trends: list) -> str:
        """Format current trends in domain"""
        if not trends:
            return "No trend data available"

        formatted = ""
        for i, trend in enumerate(trends[:10], 1):
            formatted += f"{i}. **{trend.get('trend_name', 'Unknown')}**: "
            formatted += f"{trend.get('description', 'No description')[:100]}... "
            formatted += f"(Growth: {trend.get('growth_rate', 0):.1%})\n"

        return formatted

    def _format_researcher_background(self, researcher_data: dict) -> str:
        """Format researcher background"""
        return f"""
- H-Index: {researcher_data.get('h_index', 'N/A')}
- Publications: {researcher_data.get('total_publications', 'N/A')}
- Citations: {researcher_data.get('total_citations', 'N/A')}
- Years Active: {researcher_data.get('years_active', 'N/A')}
- Key Research Areas: {researcher_data.get('research_areas', 'Not specified')}
- Recent Publications: {researcher_data.get('recent_focus', 'Not specified')}
"""


# Global agent instance
trend_agent = ResearchTrendAgent()
