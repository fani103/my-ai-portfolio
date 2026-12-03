# Prompt 01: prompt structure

**Task:** Classification - Query , complaint or feedback

## Zero Shot (before)
```
Classify as complaint, query or a feedback
"My order has not arrived"
```

## Few Shot(after)
```
Classify as complaint, query or a feedback
"Where is my invoice?" -> query
"Great service , thanks!" -> feedback
"Item arrived broken" -> complaint
user-message-to-classify : "My order has not arrived."
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | zero | 5 | 5 | 5 | 4 |
| ChatGPT | Few | 5 | 5 | 4 | 5 |
| Gemini | zero | 5 | 5 | 4 | 5 |
| Gemini | Few | 5 | 5 | 5 | 5 |
| Claude | zero | 5 | 4 | 4 | 5 |
| Claude | Few | 5 | 4 | 5 | 5 |
| Copilot | zero | 5 | 5 | 4 | 5 |
| Copilot | Few | 5 | 5 | 4 | 5 |

## Failure observed
The summary exceeded the word limit.
## Change made

## Result after change
Improved / No change / Worse

## Honest conclusion
