# Prompt 01: prompt structure

**Task:** what I wanted the AI to do

## Weak prompt (before)
```
Summarize the text below - <content in Anthropic : source - Wikipedia>
```

## Improved prompt (after)
```
Summarize the text below

CONSTRAINTS :
- Maximum 60 words
- Exactly 3 bullet points 
- Include technical jargons
- Do not add facts or citations that are not in the text

TONE : Explain in a formal Manner.

TEXT : Anthropic, PBC (stylized as ANTHROP\C and A\) is an American artificial intelligence (AI) public benefit corporation headquartered in San Francisco, California.[11][12][13] Its flagship product is Claude, a series of proprietary large language models (LLMs). In January 2021, Anthropic was founded by former members of OpenAI over disagreements on AI safety, including siblings Daniela Amodei and Dario Amodei, who are president and CEO, respectively.[14] Anthropic's initial public offering in November 2026 was the largest ever by amount raised, valuing it around $1.5 trillion, the world's most valuable AI pure play.[15]
Anthropic develops the LLM Claude in four tiers: Fable, Opus, Sonnet, and Haiku.[16] Claude is accessible via an online chatbot, an API, and Anthropic's agent harnesses: Claude Code, Cowork, Design, and Science.[17][18] Its model class Claude Mythos, a less restricted version of Fable, is available only to approved US organizations with a cybersecurity and life sciences focus. Anthropic's Project Panama buys and destructively scans millions of books to provide training data for Claude.[19] Before Project Panama, Anthropic downloaded pirated books and was sued, settling in 2025 a copyright infringement lawsuit from authors for $1.5 billion.[20]
Anthropic conducts LLM research including on mechanistic interpretability, safety, alignment, and societal impact. Notable researchers working at Anthropic include Andrej Karpathy, John M. Jumper, Jan Leike, Chris Olah, and Amanda Askell. In 2026, Anthropic employee Levent Alpöge worked with Claude models to produce major mathematical solutions, including the generalized Riemann hypothesis.
Anthropic's organizational culture is influenced by effective altruism and the rationalist community.[21][22][23] Anthropic describes advanced AI as a potential existential risk to humanity.[24] Along with other major frontier AI companies, it has faced repeated protests from those who favor banning the development of superintelligence.[25]
In business, Anthropic partners with cloud providers including Palantir. From 2024, Claude was used by the US Department of Defense (DoD) and the Intelligence Community. In 2026, Claude was used in the Iran war and the US intervention in Venezuela.[26] In February, the DoD demanded the use of Claude for all lawful purposes, but Anthropic refused to drop restrictions against mass domestic surveillance and fully autonomous weapons. The dispute led the Trump administration to phase out Anthropic products from government use; the DoD completed this in October.
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 5 | 4 | 4 | 3 |
| ChatGPT | after | 5 | 5 | 5 | 4 |
| Gemini | before | 3 | 5 | 4 | 3 |
| Gemini | after | 5 | 4 | 5 | 5 |
| Claude | before | 5 | 3 | 4 | 4 |
| Claude | after | 5 | 4 | 5 | 5 |
| Copilot | before | 5 | 3 | 4 | 3 |
| Copilot | after | 5 | 4 | 4 | 4 |

## Failure observed
The summary exceeded the word limit.
## Change made

## Result after change
Improved / No change / Worse

## Honest conclusion
