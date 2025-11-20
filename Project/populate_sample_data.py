"""
Populate Sample Data for Research Intelligence System
Run this to add sample researchers, publications, grants, etc.
"""
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from utils.database import db
from datetime import datetime, timedelta

print("=" * 70)
print("  Populating Research Intelligence Database with Sample Data")
print("=" * 70)
print()

# Sample Researchers
researchers_data = [
    {
        'name': 'Dr. Sarah Chen',
        'email': 'sarah.chen@mit.edu',
        'institution': 'Massachusetts Institute of Technology',
        'department': 'Computer Science',
        'research_domain': 'Machine Learning',
        'h_index': 45,
        'total_citations': 8500,
        'total_publications': 85,
        'orcid': '0000-0001-2345-6789',
        'google_scholar_id': 'abc123'
    },
    {
        'name': 'Prof. Michael Rodriguez',
        'email': 'm.rodriguez@stanford.edu',
        'institution': 'Stanford University',
        'department': 'Artificial Intelligence',
        'research_domain': 'Natural Language Processing',
        'h_index': 52,
        'total_citations': 12000,
        'total_publications': 95,
        'orcid': '0000-0002-3456-7890',
        'google_scholar_id': 'def456'
    },
    {
        'name': 'Dr. Emily Watson',
        'email': 'e.watson@oxford.ac.uk',
        'institution': 'University of Oxford',
        'department': 'Computer Science',
        'research_domain': 'Computer Vision',
        'h_index': 38,
        'total_citations': 6200,
        'total_publications': 72,
        'orcid': '0000-0003-4567-8901',
        'google_scholar_id': 'ghi789'
    },
    {
        'name': 'Dr. James Park',
        'email': 'j.park@cmu.edu',
        'institution': 'Carnegie Mellon University',
        'department': 'Robotics',
        'research_domain': 'Robotics and AI',
        'h_index': 41,
        'total_citations': 7800,
        'total_publications': 78,
        'orcid': '0000-0004-5678-9012',
        'google_scholar_id': 'jkl012'
    },
    {
        'name': 'Dr. Lisa Anderson',
        'email': 'l.anderson@berkeley.edu',
        'institution': 'UC Berkeley',
        'department': 'Data Science',
        'research_domain': 'Deep Learning',
        'h_index': 35,
        'total_citations': 5500,
        'total_publications': 65,
        'orcid': '0000-0005-6789-0123',
        'google_scholar_id': 'mno345'
    }
]

researcher_ids = []
print("Adding Researchers...")
for data in researchers_data:
    try:
        researcher_id = db.add_researcher(data)
        researcher_ids.append(researcher_id)
        print(f"  [OK] Added: {data['name']} (ID: {researcher_id})")
    except Exception as e:
        print(f"  [ERROR] Error adding {data['name']}: {str(e)}")

print(f"\nTotal Researchers Added: {len(researcher_ids)}")
print()

# Sample Publications
publications_data = [
    {
        'researcher_id': researcher_ids[0] if researcher_ids else 1,
        'title': 'Deep Learning for Autonomous Systems: A Comprehensive Survey',
        'abstract': 'This paper presents a comprehensive survey of deep learning techniques applied to autonomous systems. We review recent advances in perception, planning, and control using neural networks.',
        'authors': 'Sarah Chen, Michael Rodriguez, Emily Watson',
        'publication_year': 2023,
        'publication_type': 'journal',
        'venue': 'Nature Machine Intelligence',
        'venue_type': 'journal',
        'doi': '10.1038/s42256-023-00001-1',
        'citation_count': 145,
        'impact_factor': 25.3,
        'keywords': 'deep learning, autonomous systems, neural networks, computer vision',
        'research_domain': 'Machine Learning',
        'url': 'https://doi.org/10.1038/s42256-023-00001-1'
    },
    {
        'researcher_id': researcher_ids[1] if len(researcher_ids) > 1 else 1,
        'title': 'Transformer Models for Low-Resource Languages',
        'abstract': 'We propose novel transformer architectures optimized for low-resource languages. Our approach reduces training data requirements by 40% while maintaining state-of-the-art performance.',
        'authors': 'Michael Rodriguez, Sarah Chen',
        'publication_year': 2024,
        'publication_type': 'conference',
        'venue': 'ACL 2024',
        'venue_type': 'conference',
        'doi': '10.18653/v1/2024.acl-long.123',
        'citation_count': 23,
        'impact_factor': 0,
        'keywords': 'transformers, NLP, low-resource languages, language models',
        'research_domain': 'Natural Language Processing',
        'url': 'https://aclanthology.org/2024.acl-long.123'
    },
    {
        'researcher_id': researcher_ids[2] if len(researcher_ids) > 2 else 1,
        'title': 'Vision-Language Models for Medical Image Analysis',
        'abstract': 'We introduce a vision-language model trained on medical images and clinical reports. Our model achieves 94% accuracy on diagnostic tasks across multiple imaging modalities.',
        'authors': 'Emily Watson, Lisa Anderson, James Park',
        'publication_year': 2023,
        'publication_type': 'journal',
        'venue': 'Nature Medicine',
        'venue_type': 'journal',
        'doi': '10.1038/s41591-023-00002-2',
        'citation_count': 187,
        'impact_factor': 87.2,
        'keywords': 'medical imaging, vision-language models, deep learning, diagnostics',
        'research_domain': 'Computer Vision',
        'url': 'https://doi.org/10.1038/s41591-023-00002-2'
    },
    {
        'researcher_id': researcher_ids[3] if len(researcher_ids) > 3 else 1,
        'title': 'Reinforcement Learning for Robotic Manipulation in Unstructured Environments',
        'abstract': 'This work presents a reinforcement learning framework for robotic manipulation that adapts to unstructured, real-world environments without manual feature engineering.',
        'authors': 'James Park, Sarah Chen, Michael Rodriguez',
        'publication_year': 2024,
        'publication_type': 'conference',
        'venue': 'ICRA 2024',
        'venue_type': 'conference',
        'doi': '10.1109/ICRA2024.123456',
        'citation_count': 34,
        'impact_factor': 0,
        'keywords': 'robotics, reinforcement learning, manipulation, real-world AI',
        'research_domain': 'Robotics and AI',
        'url': 'https://ieeexplore.ieee.org/document/123456'
    },
    {
        'researcher_id': researcher_ids[4] if len(researcher_ids) > 4 else 1,
        'title': 'Federated Learning for Privacy-Preserving Healthcare Analytics',
        'abstract': 'We propose a federated learning approach that enables collaborative model training across healthcare institutions while preserving patient privacy through differential privacy techniques.',
        'authors': 'Lisa Anderson, Emily Watson',
        'publication_year': 2023,
        'publication_type': 'journal',
        'venue': 'JAMA Network Open',
        'venue_type': 'journal',
        'doi': '10.1001/jamanetworkopen.2023.12345',
        'citation_count': 98,
        'impact_factor': 13.8,
        'keywords': 'federated learning, privacy, healthcare, deep learning',
        'research_domain': 'Deep Learning',
        'url': 'https://jamanetwork.com/journals/jamanetworkopen/article/12345'
    }
]

publication_ids = []
print("Adding Publications...")
for data in publications_data:
    try:
        pub_id = db.add_publication(data)
        publication_ids.append(pub_id)
        print(f"  [OK] Added: {data['title'][:60]}... (ID: {pub_id})")
    except Exception as e:
        print(f"  [ERROR] Error adding publication: {str(e)}")

print(f"\nTotal Publications Added: {len(publication_ids)}")
print()

# Sample Grants
grants_data = [
    {
        'title': 'NSF CAREER: Trustworthy AI for Healthcare',
        'funding_agency': 'National Science Foundation',
        'grant_type': 'CAREER Award',
        'amount': 500000,
        'currency': 'USD',
        'research_domain': 'Machine Learning',
        'keywords': 'AI, healthcare, trustworthy AI, deep learning',
        'eligibility_criteria': 'Early career faculty (within 5 years of PhD)',
        'deadline': (datetime.now() + timedelta(days=90)).date().isoformat(),
        'duration_months': 60,
        'success_rate': 0.25,
        'description': 'This award supports early-career faculty who have the potential to serve as academic role models in research and education.',
        'requirements': 'PhD, tenure-track position, research plan, education plan'
    },
    {
        'title': 'NIH R01: Novel Deep Learning Methods for Medical Imaging',
        'funding_agency': 'National Institutes of Health',
        'grant_type': 'R01 Research Project',
        'amount': 1200000,
        'currency': 'USD',
        'research_domain': 'Computer Vision',
        'keywords': 'medical imaging, deep learning, computer vision, diagnostics',
        'eligibility_criteria': 'US-based institutions, PhD or MD',
        'deadline': (datetime.now() + timedelta(days=120)).date().isoformat(),
        'duration_months': 48,
        'success_rate': 0.18,
        'description': 'Support for innovative medical imaging research using AI and machine learning',
        'requirements': 'Specific aims, research strategy, budget, facilities'
    },
    {
        'title': 'DARPA Young Faculty Award: Autonomous Systems',
        'funding_agency': 'Defense Advanced Research Projects Agency',
        'grant_type': 'Young Faculty Award',
        'amount': 750000,
        'currency': 'USD',
        'research_domain': 'Robotics and AI',
        'keywords': 'autonomous systems, robotics, AI, defense applications',
        'eligibility_criteria': 'Untenured faculty within 3 years of PhD',
        'deadline': (datetime.now() + timedelta(days=60)).date().isoformat(),
        'duration_months': 36,
        'success_rate': 0.15,
        'description': 'Supports innovative research in autonomous systems and robotics',
        'requirements': 'Research proposal, budget, CV, letters of support'
    },
    {
        'title': 'Google Research Scholar Program: Natural Language Processing',
        'funding_agency': 'Google Research',
        'grant_type': 'Research Grant',
        'amount': 100000,
        'currency': 'USD',
        'research_domain': 'Natural Language Processing',
        'keywords': 'NLP, transformers, language models, Google',
        'eligibility_criteria': 'Faculty at any level, worldwide',
        'deadline': (datetime.now() + timedelta(days=45)).date().isoformat(),
        'duration_months': 24,
        'success_rate': 0.20,
        'description': 'Supports academic research in natural language processing and AI',
        'requirements': 'Research proposal (3 pages), budget, CV'
    },
    {
        'title': 'Microsoft Research PhD Fellowship',
        'funding_agency': 'Microsoft Research',
        'grant_type': 'Fellowship',
        'amount': 85000,
        'currency': 'USD',
        'research_domain': 'Deep Learning',
        'keywords': 'PhD, deep learning, AI, Microsoft',
        'eligibility_criteria': '2nd or 3rd year PhD students',
        'deadline': (datetime.now() + timedelta(days=30)).date().isoformat(),
        'duration_months': 24,
        'success_rate': 0.10,
        'description': 'Fellowship for exceptional PhD students in computer science and AI',
        'requirements': 'Statement of purpose, research summary, 3 letters of recommendation'
    }
]

grant_ids = []
print("Adding Grants...")
for data in grants_data:
    try:
        grant_id = db.add_grant(data)
        grant_ids.append(grant_id)
        print(f"  [OK] Added: {data['title']} (ID: {grant_id})")
    except Exception as e:
        print(f"  [ERROR] Error adding grant: {str(e)}")

print(f"\nTotal Grants Added: {len(grant_ids)}")
print()

# Sample Collaborations
if len(researcher_ids) >= 2:
    print("Adding Collaborations...")
    collaborations = [
        (researcher_ids[0], researcher_ids[1], 0.85, 5, 2, "2020,2021,2022,2023,2024", 2024, 0.78),
        (researcher_ids[0], researcher_ids[2], 0.72, 3, 1, "2022,2023,2024", 2024, 0.65),
        (researcher_ids[1], researcher_ids[3], 0.68, 2, 0, "2023,2024", 2024, 0.58),
        (researcher_ids[2], researcher_ids[4], 0.91, 4, 2, "2021,2022,2023,2024", 2024, 0.82),
    ]

    for r1, r2, strength, pubs, grants, years, last_year, overlap in collaborations:
        try:
            query = """
                INSERT INTO collaborations
                (researcher1_id, researcher2_id, collaboration_strength, shared_publications,
                 shared_grants, collaboration_years, last_collaboration_year, research_overlap_score)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """
            db.execute_insert(query, (r1, r2, strength, pubs, grants, years, last_year, overlap))
            print(f"  [OK] Added collaboration between researcher {r1} and {r2}")
        except Exception as e:
            print(f"  [ERROR] Error adding collaboration: {str(e)}")
    print()

# Sample Research Trends
print("Adding Research Trends...")
trends_data = [
    ('Large Language Models', 'Natural Language Processing', 'GPT, transformers, LLMs, BERT', 9.5, 0.45, 2500, 15000, 2024, True, False, 'Rapid growth in large-scale language models'),
    ('Multimodal AI', 'Machine Learning', 'vision-language, CLIP, multimodal learning', 8.8, 0.52, 1800, 12000, 2024, True, False, 'Integration of vision and language understanding'),
    ('Federated Learning', 'Deep Learning', 'privacy, distributed learning, federated', 7.9, 0.38, 1200, 8000, 2024, True, False, 'Privacy-preserving machine learning'),
    ('Neural Architecture Search', 'Machine Learning', 'NAS, AutoML, neural networks', 6.5, 0.15, 800, 5000, 2024, False, False, 'Automated design of neural architectures'),
    ('Explainable AI', 'Machine Learning', 'XAI, interpretability, explainability', 8.2, 0.28, 1500, 9500, 2024, True, False, 'Making AI decisions interpretable'),
]

for name, domain, keywords, pop, growth, pubs, cites, year, emerging, declining, desc in trends_data:
    try:
        query = """
            INSERT INTO research_trends
            (trend_name, research_domain, keywords, popularity_score, growth_rate,
             publication_count, citation_count, year, emerging, declining, description)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """
        db.execute_insert(query, (name, domain, keywords, pop, growth, pubs, cites, year, emerging, declining, desc))
        print(f"  [OK] Added trend: {name}")
    except Exception as e:
        print(f"  [ERROR] Error adding trend: {str(e)}")

print()

# Summary
print("=" * 70)
print("  Summary")
print("=" * 70)
stats = db.get_database_stats()
print(f"\nDatabase Statistics:")
for key, value in stats.items():
    if value > 0:
        print(f"  {key.replace('_', ' ').title()}: {value}")

print()
print("[SUCCESS] Sample data population complete!")
print()
print("You can now:")
print("  1. Run 'python start.py' and choose Web Interface")
print("  2. Select any researcher from the dropdown")
print("  3. Try Literature Review, Collaboration Discovery, or Grant Matching")
print()
print("=" * 70)
