# Prompt 05: debugging with context

**Task:** Get the AI to find and fix a Python error

## Weak prompt (before)
```
Fix this code

for i in range(5)
    print(i)
```

## Improved prompt (after)
```
ROLE: You are a Python tutor.
TASK: Find and fix the error in my code, and explain why it happened.
CODE:
for i in range(5)
    print(i)
ERROR: SyntaxError: expected ':'
EXPECTED OUTPUT: Numbers 0 to 4, one per line.
INSTRUCTIONS / CONSTRAINTS: Show the corrected code first, then explain in 2 sentences for a beginner.
```

## Scores (1 to 5)
| Tool | Version | Relevance | Format | Tone | Accuracy |
|------|---------|-----------|--------|------|----------|
| ChatGPT | before | 4 | 4 | 5 | 5 |
| ChatGPT | after | 5 |5  | 5 |5  |
| Gemini | before | 3 |  4| 4 | 5 |
| Gemini | after | 4 | 5 | 5 | 5 |
| Claude | before | 5 | 4 | 4 | 5 |
| Claude | after | 5 | 5 | 5 | 5 |
| Copilot | before |4  |5  |4  |  3|
| Copilot | after |  5|  5| 5 | 5 |

## Failure observed

## Change made

## Result after change
Improved / No change / Worse

## Honest conclusion
