"""
Add Sample Publications to Existing Researchers
Run this to populate publications for your researchers
"""
import sys
from pathlib import Path

# Add project root to path
sys.path.insert(0, str(Path(__file__).parent))

from utils.database import db

print("=" * 70)
print("  Adding Sample Publications to Researchers")
print("=" * 70)
print()

# Get existing researchers
researchers = db.get_all_researchers()

if not researchers:
    print("No researchers found! Please add researchers first.")
    sys.exit(1)

print(f"Found {len(researchers)} researcher(s):")
for r in researchers:
    print(f"  - {r['name']} (ID: {r['id']})")
print()

# Sample publications for each researcher
publications_templates = [
    {
        'title': 'Deep Learning for Autonomous Systems: A Comprehensive Survey',
        'abstract': 'This paper presents a comprehensive survey of deep learning techniques applied to autonomous systems. We review recent advances in perception, planning, and control using neural networks. Our analysis covers convolutional neural networks for vision, recurrent networks for sequential decision making, and reinforcement learning for end-to-end control.',
        'authors': '{researcher_name}, et al.',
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
        'title': 'Efficient Transformers for Natural Language Processing',
        'abstract': 'We propose novel transformer architectures optimized for efficiency without sacrificing performance. Our approach reduces training data requirements by 40% while maintaining state-of-the-art results on GLUE benchmarks. We introduce sparse attention mechanisms and knowledge distillation techniques.',
        'authors': '{researcher_name}, John Smith',
        'publication_year': 2024,
        'publication_type': 'conference',
        'venue': 'ACL 2024',
        'venue_type': 'conference',
        'doi': '10.18653/v1/2024.acl-long.123',
        'citation_count': 23,
        'impact_factor': 0,
        'keywords': 'transformers, NLP, efficiency, attention mechanisms',
        'research_domain': 'Natural Language Processing',
        'url': 'https://aclanthology.org/2024.acl-long.123'
    },
    {
        'title': 'Vision-Language Models for Medical Image Analysis',
        'abstract': 'We introduce a vision-language model trained on medical images and clinical reports. Our model achieves 94% accuracy on diagnostic tasks across multiple imaging modalities including X-rays, CT scans, and MRIs. The approach leverages contrastive learning and cross-modal attention.',
        'authors': '{researcher_name}, Emily Watson, James Park',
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
        'title': 'Reinforcement Learning for Real-World Robotics',
        'abstract': 'This work presents a reinforcement learning framework for robotic manipulation that adapts to unstructured, real-world environments. We demonstrate successful transfer from simulation to reality using domain randomization and progressive training curricula.',
        'authors': '{researcher_name}, Sarah Chen',
        'publication_year': 2024,
        'publication_type': 'conference',
        'venue': 'ICRA 2024',
        'venue_type': 'conference',
        'doi': '10.1109/ICRA2024.123456',
        'citation_count': 34,
        'impact_factor': 0,
        'keywords': 'robotics, reinforcement learning, manipulation, sim-to-real',
        'research_domain': 'Robotics and AI',
        'url': 'https://ieeexplore.ieee.org/document/123456'
    },
    {
        'title': 'Federated Learning for Privacy-Preserving Healthcare Analytics',
        'abstract': 'We propose a federated learning approach that enables collaborative model training across healthcare institutions while preserving patient privacy through differential privacy techniques. Our method achieves performance comparable to centralized training while providing formal privacy guarantees.',
        'authors': '{researcher_name}, Lisa Anderson',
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
    },
    {
        'title': 'Graph Neural Networks for Drug Discovery',
        'abstract': 'We develop graph neural network architectures for molecular property prediction and drug-target interaction modeling. Our approach outperforms traditional methods by 15% on standard benchmarks and has led to the discovery of three promising drug candidates.',
        'authors': '{researcher_name}, Michael Chen, Sophia Lee',
        'publication_year': 2022,
        'publication_type': 'journal',
        'venue': 'Nature Chemistry',
        'venue_type': 'journal',
        'doi': '10.1038/s41557-022-00001-1',
        'citation_count': 256,
        'impact_factor': 24.5,
        'keywords': 'graph neural networks, drug discovery, molecular modeling',
        'research_domain': 'Machine Learning',
        'url': 'https://doi.org/10.1038/s41557-022-00001-1'
    },
    {
        'title': 'Self-Supervised Learning for Computer Vision',
        'abstract': 'This paper introduces a novel self-supervised learning approach that achieves comparable performance to supervised methods on ImageNet classification while using only unlabeled data. We leverage contrastive learning with augmentation strategies.',
        'authors': '{researcher_name}',
        'publication_year': 2023,
        'publication_type': 'conference',
        'venue': 'CVPR 2023',
        'venue_type': 'conference',
        'doi': '10.1109/CVPR2023.00123',
        'citation_count': 178,
        'impact_factor': 0,
        'keywords': 'self-supervised learning, computer vision, contrastive learning',
        'research_domain': 'Computer Vision',
        'url': 'https://openaccess.thecvf.com/content/CVPR2023/html/paper.html'
    },
    {
        'title': 'Multimodal Learning: Bridging Vision and Language',
        'abstract': 'We present a unified framework for multimodal learning that jointly processes visual and textual information. Our model achieves state-of-the-art results on visual question answering, image captioning, and visual reasoning tasks.',
        'authors': '{researcher_name}, David Liu, Anna Martinez',
        'publication_year': 2024,
        'publication_type': 'journal',
        'venue': 'IEEE Transactions on Pattern Analysis and Machine Intelligence',
        'venue_type': 'journal',
        'doi': '10.1109/TPAMI.2024.12345',
        'citation_count': 67,
        'impact_factor': 24.3,
        'keywords': 'multimodal learning, vision-language, VQA, image captioning',
        'research_domain': 'Machine Learning',
        'url': 'https://ieeexplore.ieee.org/document/12345'
    }
]

# Add publications for each researcher
total_added = 0

for researcher in researchers:
    print(f"\nAdding publications for: {researcher['name']}")

    # Add 5-8 publications per researcher
    for i, template in enumerate(publications_templates[:6]):  # First 6 papers
        pub_data = template.copy()
        pub_data['researcher_id'] = researcher['id']
        pub_data['authors'] = pub_data['authors'].format(researcher_name=researcher['name'])

        try:
            pub_id = db.add_publication(pub_data)
            total_added += 1
            print(f"  [OK] Added: {pub_data['title'][:50]}... (ID: {pub_id})")
        except Exception as e:
            print(f"  [SKIP] {pub_data['title'][:50]}... (already exists or error)")

print()
print("=" * 70)
print(f"  Added {total_added} publications total")
print("=" * 70)
print()

# Show updated stats
stats = db.get_database_stats()
print("Updated Database Statistics:")
print(f"  Researchers: {stats.get('researchers', 0)}")
print(f"  Publications: {stats.get('publications', 0)}")
print(f"  Grants: {stats.get('grants', 0)}")
print(f"  Collaborations: {stats.get('collaborations', 0)}")
print()
print("[SUCCESS] You can now run Literature Review analysis!")
print()
print("Next steps:")
print("  1. Run: python start.py")
print("  2. Choose: Web Interface (Option 1)")
print("  3. Go to: Literature Review page")
print("  4. Select: Any researcher")
print("  5. Click: Analyze Literature")
print()
print("=" * 70)
