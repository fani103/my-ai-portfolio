# Summary Sample: How Tokenization Works

**Source:** my own notebook `2-ai-coding/GenAI_foundations (1).ipynb`

**Prompt used:**
> Summarize in exactly 4 bullet points, under 80 words, how a tokenizer turns text into numbers for a language model. Beginner level. Use only facts about tokenization, no extra claims.

## AI Summary
- A tokenizer splits text into small pieces called **tokens** (whole words or parts of words).
- Each token has a fixed **ID number** from the model's vocabulary. The model reads only these numbers.
- Example from my notebook: GPT-2 turned "Generative AI is Amazing" into 5 IDs: `[8645, 876, 9552, 318, 23181]`.
- Models have token limits, and API usage is often counted in tokens, so token count affects cost and length.

## My Review
| Check | Result |
|-------|--------|
| Exactly 4 bullet points | Yes |
| Under 80 words | Yes, 69 words |
| Example matches my notebook | Yes, the 5 token IDs are the same as the output in my notebook |
| Only tokenization facts | Yes, no extra claims |

**Code behind the example** (from my notebook):
```python
from transformers import AutoTokenizer

tok = AutoTokenizer.from_pretrained("gpt2")
text = "Generative AI is Amazing"
ids = tok.encode(text)
print(ids)   # [8645, 876, 9552, 318, 23181]
```

**What I learned:** the model never sees the words themselves. It only sees the ID numbers, so the number of tokens can be different from the number of words.
