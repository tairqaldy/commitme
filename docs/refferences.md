https://github.com/ghcli/gh-commit  (only with API keys and in cloud)

https://www.gitkraken.com/lp/e3?source=paid_search&utm_term=git%20tools&utm_campaign=GKC+-+Search+-+Netherlands+-+Desktop&utm_source=adwords&utm_medium=ppc&hsa_acc=1130375851&hsa_cam=21698084347&hsa_grp=172598585252&hsa_ad=713175669975&hsa_src=g&hsa_tgt=kwd-13217984237&hsa_kw=git%20tools&hsa_mt=b&hsa_net=adwords&hsa_ver=3&gad_source=1&gad_campaignid=21698084347&gbraid=0AAAAADeUjDGgC9qx_MoOhzIiRowNL4lap&gclid=CjwKCAiAjc7KBhBvEiwAE2BDOVoJ5egespZQGXvvXbGEgdUrWB9zDl9KJplP5-7H4gRXSIi4op0BdxoC1D8QAvD_BwE - (desktop git GUI with amany functions, but no auto commit generation)

https://codemetrics.ai/ai-commit-summaries?gad_source=1&gad_campaignid=22322804382&gbraid=0AAAAAD_jWHQI8gvUOVmHBV0KqSJW_0mwT&gclid=CjwKCAiAjc7KBhBvEiwAE2BDOe8gHvHI0OlZK4lQdlJ2NqYW-IuJ13yV7SkqIUlkVZRDx5bMaGxFxxoCGMEQAvD_BwE - (writes a summary of existing commits, uses existing models API and only in cloud.) (good idea to implement review and generation of explanations to existing commits as well later, cool! But, i think that if commit message written correctly you dont need to try to "summarize and explain existing ones")

https://www.reddit.com/r/LocalLLaMA/comments/1i01j4k/psa_you_can_use_ollama_to_generate_your_git/ - (users and people complayning that AI only generates "what" changed, but not "why") quote: "I mean please don't use AI to generate commit messages because it will only tell you what changed without saying why. Or worse, it'll guess or make the reason up. The git commit message needs to tell people (even your future self) why you made those changes."

and ofcourse AI agents generating commit messages on their own FOR MONEY (API requests) and eating up context window, as well as not ACTUALLY mentioning WHY and correctly WHAT changed as context window is really limited.

10 years ago stack overflow question about "How to automatically generate commit message": https://stackoverflow.com/questions/35010953/how-to-automatically-generate-commit-message

found already made solutions that solves this task:
https://github.com/Nutlope/aicommits
https://www.conventionalcommits.org/en/v1.0.0/

idea for project name: "commitme", domain where i will be distributing: commitme.tech

dataset commits meta: https://huggingface.co/datasets/bigcode/commitpackmeta

---

## Research Incorporated ✅

All research findings have been incorporated into:

- **PRD.md**: Added competitive analysis, differentiation strategy, "why-aware" features
- **COMPETITIVE_ANALYSIS.md**: Detailed analysis of competitors and our advantages
- **DIFFERENTIATION_SUMMARY.md**: Quick reference for key differentiators
- **README.md**: Updated with competitive positioning and "why" focus
- **PROJECT_STRUCTURE.md**: Added context_analyzer.py for "why" understanding

**Key Insight**: The "why" problem is our PRIMARY DIFFERENTIATOR. All existing tools fail here, and Reddit users explicitly complain about it. This is our competitive advantage.
