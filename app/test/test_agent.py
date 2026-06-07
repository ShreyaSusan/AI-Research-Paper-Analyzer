from app.agents.paper_analysis_agent import (
    PaperAnalysisAgent
)

sample_text = """
This paper proposes a transformer-based framework
for research gap identification.
Experiments were conducted on 100 papers.
Future work includes larger datasets.
"""

result = PaperAnalysisAgent.analyze(
    sample_text
)

print(result)