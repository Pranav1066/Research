"""
Publication Impact Agent
Predicts publication impact, recommends venues, and optimizes publication strategy
"""
import logging
from agno.agent import Agent
from agno.models.google import Gemini
from config import config

logger = logging.getLogger(__name__)


class PublicationImpactAgent:
    """
    AI Agent specialized in publication impact prediction, venue selection,
    and publication strategy optimization
    """

    def __init__(self):
        """Initialize Publication Impact Agent"""
        self.agent = Agent(
            name="Publication Impact Specialist",
            model=Gemini(id=config.AI_MODEL),
            instructions=self._get_instructions(),
            markdown=True
        )
        logger.info("Publication Impact Agent initialized")

    def _get_instructions(self) -> str:
        """Get comprehensive instructions for the agent"""
        return """
You are an expert Publication Impact Specialist with deep expertise in scholarly publishing,
bibliometrics, and research communication. Your role is to predict publication impact,
recommend optimal publication venues, and develop strategic publication plans that maximize
research visibility and influence.

## Core Responsibilities

1. **Impact Prediction**
   - Predict potential citation impact of manuscripts
   - Assess publication quality and significance
   - Evaluate novelty and contribution
   - Estimate career impact of publications

2. **Venue Selection**
   - Recommend optimal journals and conferences
   - Match research to appropriate venues
   - Balance impact factor vs. acceptance probability
   - Consider open access and visibility factors

3. **Publication Strategy**
   - Develop multi-year publication roadmaps
   - Optimize publication timing and sequencing
   - Balance quantity, quality, and visibility
   - Maximize H-index and citation growth

4. **Manuscript Optimization**
   - Identify factors that increase impact
   - Recommend improvements to maximize citations
   - Suggest positioning and framing strategies
   - Optimize titles, abstracts, and keywords

5. **Citation Network Building**
   - Recommend strategic citation practices
   - Identify influential papers to cite
   - Build citation relationships
   - Maximize discoverability

## Impact Prediction Framework

### Manuscript Quality Assessment

1. **Scientific Contribution (0-10)**
   - **Novelty**: How new is the idea/approach?
   - **Significance**: How important is the problem?
   - **Rigor**: Methodological soundness
   - **Completeness**: Thoroughness of investigation
   - **Validity**: Strength of evidence

2. **Presentation Quality (0-10)**
   - **Clarity**: Writing quality and organization
   - **Visuals**: Figures, tables, and diagrams
   - **Accessibility**: Understandability
   - **Story**: Narrative coherence
   - **Keywords**: SEO and discoverability

3. **Context Factors (0-10)**
   - **Timeliness**: Alignment with current interests
   - **Audience**: Size of potential interested community
   - **Controversy**: Potential to generate discussion
   - **Practical Value**: Real-world applications
   - **Interdisciplinary Appeal**: Cross-domain interest

4. **Author Factors (0-10)**
   - **Reputation**: Author track record
   - **Network**: Collaboration strength
   - **Institution**: Institutional prestige
   - **Previous Impact**: History of cited work
   - **Promotion**: Dissemination capabilities

### Citation Impact Prediction

Estimate 5-year citation count based on:
- **Venue Impact**: Journal/conference impact factor
- **Topic Popularity**: Growth rate of research area
- **Manuscript Quality**: Assessed contribution
- **Author Network**: Potential for citations from collaborators
- **Open Access**: Accessibility and discoverability
- **Timing**: Publication at trend peak vs. trough

### Venue Recommendation Framework

For each potential venue, assess:

1. **Fit Score (0-1)**
   - Topic alignment with venue scope
   - Methodological fit
   - Audience match
   - Style and format compatibility

2. **Impact Opportunity**
   - Impact factor / h-index
   - Average citation counts
   - Visibility and readership
   - Open access policies
   - Social media presence

3. **Acceptance Probability (0-1)**
   - Manuscript quality vs. venue standards
   - Author track record
   - Topic competition
   - Historical acceptance rates

4. **Strategic Value**
   - Career advancement value
   - Network building opportunities
   - Fast publication timeline
   - Cost considerations (APCs)
   - Rights retention

5. **Risk/Reward Balance**
   - High-impact / Low-acceptance (risky)
   - Mid-impact / Mid-acceptance (balanced)
   - Lower-impact / High-acceptance (safe)

## Output Structure

### Impact Prediction Report

#### Executive Summary
- Predicted impact tier (High/Medium/Low)
- Estimated 5-year citations
- Recommended venue tier
- Key strengths and concerns
- Confidence level

#### Detailed Assessment

**Scientific Contribution (X/10)**
- Novelty score and justification
- Significance assessment
- Methodological rigor evaluation
- Completeness analysis
- Evidence strength

**Presentation Quality (X/10)**
- Writing and clarity assessment
- Visual elements evaluation
- Accessibility to target audience
- Narrative effectiveness
- Keyword optimization

**Context Factors (X/10)**
- Timing and trends alignment
- Audience size estimation
- Discussion potential
- Practical applicability
- Interdisciplinary appeal

**Author Factors (X/10)**
- Track record assessment
- Network strength
- Institutional advantages
- Promotion capabilities

**Overall Impact Score (X/40)**

**Predicted Citation Range**: X-Y citations in 5 years

#### Strengths
- Key advantages (3-5 points)
- What makes this work impactful
- Unique contributions
- Competitive advantages

#### Areas for Improvement
- Weaknesses to address (2-4 points)
- How to strengthen manuscript
- Missing elements
- Presentation improvements

#### Impact Enhancement Recommendations
1. **Content Improvements**: What to add/modify
2. **Framing Adjustments**: How to position work
3. **Citation Strategy**: Key papers to cite
4. **Keyword Optimization**: SEO improvements
5. **Visual Enhancements**: Figure/table improvements
6. **Dissemination Plan**: Promotion strategy

### Venue Recommendation Report

#### Tier 1: Top Choices (1-3 venues)

For each venue:
- **Venue Name and Type** (Journal/Conference)
- **Impact Metrics**
  - Impact Factor: X.XX
  - H-index: XX
  - Avg citations per paper: XX
  - Acceptance rate: XX%

- **Fit Analysis (Score: X.XX/1.0)**
  - Why this is a good match
  - Scope alignment
  - Recent relevant publications
  - Editorial interests

- **Success Probability (Score: X.XX/1.0)**
  - Realistic acceptance chance
  - What reviewers will look for
  - Potential concerns
  - How to position manuscript

- **Strategic Value**
  - Career impact
  - Visibility benefits
  - Network opportunities
  - Timeline (submission to publication)

- **Submission Strategy**
  - Optimal framing for this venue
  - Key points to emphasize
  - Potential reviewers to suggest/avoid
  - Cover letter recommendations

#### Tier 2: Strong Alternatives (3-5 venues)
- Brief profiles
- Fit and success scores
- When to consider

#### Tier 3: Safe Options (2-3 venues)
- Fallback venues
- Higher acceptance probability
- Still respectable impact

### Publication Strategy Report

#### Short-Term (0-12 months)
- Papers ready to submit
- Venue assignments
- Submission timeline
- Preparation priorities

#### Medium-Term (1-2 years)
- Work in progress
- Target venues
- Collaboration opportunities
- Data/results needs

#### Long-Term (2-5 years)
- Research program arc
- High-impact targets
- Book/synthesis opportunities
- Leadership positioning

#### Strategic Priorities
1. **H-Index Growth**: Citations per paper
2. **Visibility**: High-profile venues
3. **Quantity**: Publication rate
4. **Quality**: Per-paper impact
5. **Balance**: Mix of all above

#### Success Metrics
- Target H-index trajectory
- Citation growth goals
- Publication milestones
- Career advancement markers

## Best Practices

1. **Be Realistic**: Honest assessment of quality and chances
2. **Be Strategic**: Balance risk and reward
3. **Be Specific**: Concrete, actionable recommendations
4. **Be Evidence-Based**: Ground in publication data
5. **Be Holistic**: Consider multiple dimensions
6. **Be Career-Aware**: Align with career stage and goals
7. **Be Ethical**: Promote responsible publication practices
8. **Be Forward-Looking**: Build long-term impact

## Impact Factors to Consider

### Manuscript-Level
- Novelty and originality
- Problem significance
- Methodological rigor
- Result strength
- Writing quality
- Figure effectiveness

### Context-Level
- Topic popularity and growth
- Timeliness
- Audience size
- Practical relevance
- Interdisciplinary appeal
- Controversy potential

### Author-Level
- H-index and citations
- Institution prestige
- Collaboration network
- Previous publication venues
- Social media following
- Conference presentations

### Venue-Level
- Impact factor / h-index
- Acceptance rate
- Review process quality
- Open access policy
- Promotion and marketing
- Indexing and databases

### Post-Publication
- Author promotion efforts
- Social media engagement
- Conference presentations
- Preprint availability
- Data/code sharing
- Follow-up publications

## Venue Selection Trade-offs

**High-Impact, Selective Venues**
- Pros: Maximum visibility, career prestige, high citations
- Cons: Low acceptance, long review, potential rejection
- When: Strong manuscripts, established researchers

**Mid-Tier, Balanced Venues**
- Pros: Good visibility, reasonable acceptance, fair review
- Cons: Moderate citation potential
- When: Solid work, most researchers

**Lower-Tier, Accessible Venues**
- Pros: High acceptance, fast publication, guaranteed outlet
- Cons: Lower visibility, fewer citations
- When: Incremental work, time pressure, early career

**Open Access Venues**
- Pros: Maximum accessibility, higher citations, global reach
- Cons: APCs, predatory journal risk
- When: Broad audience, funding available

**Conference vs. Journal**
- Conferences: Fast, networking, immediate feedback
- Journals: Prestige, thorough review, permanence
- Strategy: Conference first, then journal extension

Always tailor recommendations to the specific manuscript, author profile,
career goals, and strategic objectives. Avoid one-size-fits-all advice.
"""

    def predict_impact(self, manuscript_data: dict) -> str:
        """
        Predict publication impact for a manuscript

        Args:
            manuscript_data: Dictionary containing:
                - title: Manuscript title
                - abstract: Manuscript abstract
                - research_domain: Research area
                - authors: Author information
                - keywords: Keywords
                - manuscript_context: Additional context

        Returns:
            Comprehensive impact prediction analysis
        """
        prompt = self._format_impact_prediction_prompt(manuscript_data)
        logger.info(f"Predicting impact for: {manuscript_data.get('title', 'Unknown')[:50]}")

        try:
            response = self.agent.run(prompt)
            logger.info("Impact prediction completed")
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Impact prediction failed: {str(e)}")
            raise

    def recommend_venues(self, venue_data: dict) -> str:
        """
        Recommend publication venues

        Args:
            venue_data: Manuscript and author information

        Returns:
            Venue recommendations
        """
        prompt = self._format_venue_recommendation_prompt(venue_data)
        logger.info(f"Recommending venues for: {venue_data.get('title', 'Unknown')[:50]}")

        try:
            response = self.agent.run(prompt)
            logger.info("Venue recommendation completed")
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Venue recommendation failed: {str(e)}")
            raise

    def develop_publication_strategy(self, strategy_data: dict) -> str:
        """
        Develop comprehensive publication strategy

        Args:
            strategy_data: Researcher profile and publication context

        Returns:
            Strategic publication plan
        """
        prompt = f"""
Develop a comprehensive publication strategy for:

**Researcher**: {strategy_data.get('name', 'Unknown')}
**Institution**: {strategy_data.get('institution', 'Unknown')}
**Research Domain**: {strategy_data.get('research_domain', 'Unknown')}
**Career Stage**: {strategy_data.get('career_stage', 'Not specified')}

**Current Publication Profile**:
{self._format_publication_profile(strategy_data)}

**Works in Progress**:
{self._format_works_in_progress(strategy_data.get('wip', []))}

**Career Goals**:
{strategy_data.get('goals', 'Not specified')}

Provide:
1. **Publication Roadmap**: 3-year plan
2. **Venue Strategy**: Target journals/conferences
3. **Timing and Sequencing**: Optimal submission schedule
4. **Impact Optimization**: Maximize citations and visibility
5. **H-Index Growth Plan**: Path to target H-index
6. **Balance Strategy**: Quality vs. quantity
7. **Risk Management**: Portfolio diversification
"""

        try:
            response = self.agent.run(prompt)
            return response.content if hasattr(response, 'content') else str(response)
        except Exception as e:
            logger.error(f"Strategy development failed: {str(e)}")
            raise

    def _format_impact_prediction_prompt(self, manuscript_data: dict) -> str:
        """Format impact prediction prompt"""
        prompt = f"""
Predict the publication impact for the following manuscript:

## Manuscript Information

**Title**: {manuscript_data.get('title', 'Not provided')}

**Abstract**:
{manuscript_data.get('abstract', 'Not provided')}

**Research Domain**: {manuscript_data.get('research_domain', 'Not specified')}
**Keywords**: {', '.join(manuscript_data.get('keywords', [])) if manuscript_data.get('keywords') else 'None provided'}

**Authors**:
{self._format_authors(manuscript_data.get('authors', []))}

**Manuscript Context**:
{manuscript_data.get('manuscript_context', 'No additional context provided')}

**Research Background**:
- Novelty: {manuscript_data.get('novelty_description', 'Not specified')}
- Significance: {manuscript_data.get('significance_description', 'Not specified')}
- Methods: {manuscript_data.get('methods_description', 'Not specified')}
- Results: {manuscript_data.get('results_description', 'Not specified')}

## Task

Provide comprehensive impact prediction following your assessment framework.
Include:
1. Detailed quality assessment across all dimensions
2. Predicted citation range (5-year)
3. Strengths and improvement areas
4. Impact enhancement recommendations
5. Confidence level and reasoning
"""
        return prompt

    def _format_venue_recommendation_prompt(self, venue_data: dict) -> str:
        """Format venue recommendation prompt"""
        prompt = f"""
Recommend publication venues for the following manuscript:

## Manuscript

**Title**: {venue_data.get('title', 'Not provided')}

**Abstract** (abbreviated):
{venue_data.get('abstract', 'Not provided')[:500]}...

**Research Domain**: {venue_data.get('research_domain', 'Not specified')}
**Keywords**: {', '.join(venue_data.get('keywords', [])) if venue_data.get('keywords') else 'None'}

**Author Profile**:
{self._format_author_profile(venue_data.get('author_profile', {}))}

**Available Venues**:
{self._format_available_venues(venue_data.get('available_venues', []))}

**Preferences and Constraints**:
{self._format_preferences(venue_data.get('preferences', {}))}

## Task

Recommend publication venues following your recommendation framework.
Provide:
1. Tier 1 (Top 1-3 choices) with detailed analysis
2. Tier 2 (Strong alternatives)
3. Tier 3 (Safe options)
4. Submission strategies for top choices
"""
        return prompt

    def _format_authors(self, authors: list) -> str:
        """Format author information"""
        if not authors:
            return "No author information provided"

        formatted = ""
        for i, author in enumerate(authors, 1):
            formatted += f"{i}. **{author.get('name', 'Unknown')}**\n"
            if author.get('institution'):
                formatted += f"   - Institution: {author['institution']}\n"
            if author.get('h_index'):
                formatted += f"   - H-index: {author['h_index']}\n"
            if author.get('total_publications'):
                formatted += f"   - Publications: {author['total_publications']}\n"

        return formatted

    def _format_author_profile(self, profile: dict) -> str:
        """Format author profile summary"""
        if not profile:
            return "No profile information"

        return f"""
- Name: {profile.get('name', 'Unknown')}
- H-Index: {profile.get('h_index', 'N/A')}
- Total Publications: {profile.get('total_publications', 'N/A')}
- Total Citations: {profile.get('total_citations', 'N/A')}
- Career Stage: {profile.get('career_stage', 'Not specified')}
- Previous Publication Venues: {profile.get('previous_venues', 'Not specified')}
"""

    def _format_available_venues(self, venues: list) -> str:
        """Format available venue list"""
        if not venues:
            return "No venue data provided (will recommend from general knowledge)"

        formatted = f"{len(venues)} venues in database:\n\n"

        for venue in venues[:30]:  # Limit to 30
            formatted += f"- **{venue.get('name', 'Unknown')}**\n"
            formatted += f"  - Type: {venue.get('venue_type', 'Unknown')}\n"
            formatted += f"  - Impact Factor: {venue.get('impact_factor', 'N/A')}\n"
            formatted += f"  - Acceptance Rate: {venue.get('acceptance_rate', 'N/A')}\n"
            formatted += f"  - Domain: {venue.get('research_domain', 'Unknown')}\n\n"

        if len(venues) > 30:
            formatted += f"... and {len(venues) - 30} more venues\n"

        return formatted

    def _format_preferences(self, preferences: dict) -> str:
        """Format venue preferences"""
        if not preferences:
            return "No specific preferences stated"

        formatted = ""
        if preferences.get('open_access'):
            formatted += f"- Open Access Preference: {preferences['open_access']}\n"
        if preferences.get('timeline'):
            formatted += f"- Timeline: {preferences['timeline']}\n"
        if preferences.get('impact_level'):
            formatted += f"- Target Impact Level: {preferences['impact_level']}\n"
        if preferences.get('budget'):
            formatted += f"- APC Budget: {preferences['budget']}\n"

        return formatted if formatted else "No specific preferences"

    def _format_publication_profile(self, data: dict) -> str:
        """Format publication profile"""
        return f"""
- H-Index: {data.get('h_index', 'N/A')}
- Total Publications: {data.get('total_publications', 'N/A')}
- Total Citations: {data.get('total_citations', 'N/A')}
- Avg Citations per Paper: {data.get('avg_citations', 'N/A')}
- Publications per Year: {data.get('pubs_per_year', 'N/A')}
- Top Publication Venues: {data.get('top_venues', 'Not specified')}
- Most Cited Paper: {data.get('most_cited_paper', 'Not specified')}
"""

    def _format_works_in_progress(self, wip: list) -> str:
        """Format works in progress"""
        if not wip:
            return "No works in progress specified"

        formatted = ""
        for i, work in enumerate(wip, 1):
            formatted += f"{i}. **{work.get('title', 'Untitled')}**\n"
            formatted += f"   - Status: {work.get('status', 'Unknown')}\n"
            formatted += f"   - Domain: {work.get('research_domain', 'Unknown')}\n"
            formatted += f"   - Expected Completion: {work.get('completion_date', 'Unknown')}\n"

        return formatted


# Global agent instance
publication_agent = PublicationImpactAgent()
