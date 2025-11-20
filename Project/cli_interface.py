"""
Command Line Interface for Research Intelligence System
"""
import click
from tabulate import tabulate
from colorama import init, Fore, Style
import logging

from config import config
from agents.orchestrator import orchestrator
from utils.database import db
from utils.logger import setup_logger

# Initialize colorama and logging
init(autoreset=True)
logger = setup_logger('cli_interface')


@click.group()
def cli():
    """Research Intelligence System CLI"""
    click.echo(f"{Fore.CYAN}{'='*60}")
    click.echo(f"{Fore.GREEN}{config.APP_NAME} v{config.APP_VERSION}")
    click.echo(f"{Fore.CYAN}{'='*60}{Style.RESET_ALL}\n")


@cli.command()
def status():
    """Show system status"""
    try:
        stats = db.get_database_stats()
        click.echo(f"\n{Fore.YELLOW}System Status:{Style.RESET_ALL}\n")

        data = [[k.replace('_', ' ').title(), v] for k, v in stats.items()]
        click.echo(tabulate(data, headers=['Metric', 'Count'], tablefmt='grid'))

        click.echo(f"\n{Fore.GREEN}✓ System operational{Style.RESET_ALL}\n")
    except Exception as e:
        click.echo(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")


@cli.command()
def list_researchers():
    """List all researchers"""
    try:
        researchers = db.get_all_researchers()

        if not researchers:
            click.echo(f"{Fore.YELLOW}No researchers found{Style.RESET_ALL}")
            return

        click.echo(f"\n{Fore.YELLOW}Researchers ({len(researchers)}):{Style.RESET_ALL}\n")

        data = [
            [
                r['id'],
                r['name'],
                r['institution'],
                r['research_domain'],
                r['h_index'],
                r['total_publications']
            ]
            for r in researchers[:20]
        ]

        headers = ['ID', 'Name', 'Institution', 'Domain', 'H-Index', 'Publications']
        click.echo(tabulate(data, headers=headers, tablefmt='grid'))

        if len(researchers) > 20:
            click.echo(f"\n... and {len(researchers) - 20} more researchers")

    except Exception as e:
        click.echo(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")


@cli.command()
@click.argument('researcher_id', type=int)
def analyze_literature(researcher_id):
    """Analyze literature for a researcher"""
    try:
        click.echo(f"\n{Fore.YELLOW}Running literature review analysis...{Style.RESET_ALL}\n")

        result = orchestrator.analyze_literature_review(researcher_id)

        click.echo(f"{Fore.GREEN}Analysis Complete:{Style.RESET_ALL}\n")
        click.echo(result)

    except Exception as e:
        click.echo(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")


@cli.command()
@click.argument('researcher_id', type=int)
def find_collaborators(researcher_id):
    """Discover collaboration opportunities"""
    try:
        click.echo(f"\n{Fore.YELLOW}Discovering collaboration opportunities...{Style.RESET_ALL}\n")

        result = orchestrator.discover_collaborations(researcher_id)

        click.echo(f"{Fore.GREEN}Analysis Complete:{Style.RESET_ALL}\n")
        click.echo(result)

    except Exception as e:
        click.echo(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")


@cli.command()
@click.argument('researcher_id', type=int)
def match_grants(researcher_id):
    """Match grants for a researcher"""
    try:
        click.echo(f"\n{Fore.YELLOW}Matching grant opportunities...{Style.RESET_ALL}\n")

        result = orchestrator.match_grants(researcher_id)

        click.echo(f"{Fore.GREEN}Analysis Complete:{Style.RESET_ALL}\n")
        click.echo(result)

    except Exception as e:
        click.echo(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")


@cli.command()
@click.argument('research_domain')
def analyze_trends(research_domain):
    """Analyze research trends in a domain"""
    try:
        click.echo(f"\n{Fore.YELLOW}Analyzing research trends...{Style.RESET_ALL}\n")

        result = orchestrator.analyze_research_trends(research_domain)

        click.echo(f"{Fore.GREEN}Analysis Complete:{Style.RESET_ALL}\n")
        click.echo(result)

    except Exception as e:
        click.echo(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")


@cli.command()
@click.argument('researcher_id', type=int)
def comprehensive(researcher_id):
    """Run comprehensive analysis"""
    try:
        click.echo(f"\n{Fore.YELLOW}Running comprehensive analysis...{Style.RESET_ALL}\n")

        results = orchestrator.comprehensive_researcher_analysis(researcher_id)

        click.echo(f"{Fore.GREEN}Analysis Complete:{Style.RESET_ALL}\n")

        for analysis_type, result in results.items():
            click.echo(f"\n{Fore.CYAN}{'='*60}")
            click.echo(f"{analysis_type.upper().replace('_', ' ')}")
            click.echo(f"{'='*60}{Style.RESET_ALL}\n")
            click.echo(result)

    except Exception as e:
        click.echo(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")


@cli.command()
@click.argument('researcher_id', type=int)
def summary(researcher_id):
    """Get researcher summary"""
    try:
        summary = orchestrator.get_analysis_summary(researcher_id)

        researcher = summary['researcher']

        click.echo(f"\n{Fore.YELLOW}Researcher Summary:{Style.RESET_ALL}\n")
        click.echo(f"{Fore.CYAN}Name:{Style.RESET_ALL} {researcher['name']}")
        click.echo(f"{Fore.CYAN}Institution:{Style.RESET_ALL} {researcher.get('institution', 'N/A')}")
        click.echo(f"{Fore.CYAN}Domain:{Style.RESET_ALL} {researcher.get('research_domain', 'N/A')}")
        click.echo(f"\n{Fore.YELLOW}Metrics:{Style.RESET_ALL}")
        click.echo(f"  H-Index: {summary['h_index']}")
        click.echo(f"  Publications: {summary['publication_count']}")
        click.echo(f"  Citations: {summary['total_citations']}")
        click.echo(f"  Avg Citations/Paper: {summary['avg_citations_per_paper']:.1f}")
        click.echo(f"  Collaborations: {summary['collaboration_count']}")
        click.echo(f"  Grant Applications: {summary['grant_application_count']}")
        click.echo(f"  Grant Success Rate: {summary['grant_success_rate']:.1%}\n")

    except Exception as e:
        click.echo(f"{Fore.RED}Error: {str(e)}{Style.RESET_ALL}")


if __name__ == '__main__':
    cli()
