# Summary Sample: How Tokenization Works

**Source:** my own notebook `2-ai-coding/GenAI_foundations (1).ipynb` and class notes.

**Prompt used:**
> Summarize in exactly 4 bullet points, under 80 words, how a tokenizer turns text into numbers for a language model. Beginner level. Use only facts about tokenization, no extra claims.

## AI Summary
- A tokenizer splits text into small pieces called **tokens** (whole words or parts of words).
- Each token has a fixed **ID number** from the model's vocabulary. The model reads only these numbers.
- Example from my notebook: GPT-2 turned "Generative AI is Amazing" into 5 IDs: `[8645, 876, 9552, 318, 23181]`.
- Models have token limits, and API usage is often counted in tokens, so token count affects cost and length.

## My Review
- I checked the example against my notebook output. The 5 IDs match exactly.
- Word count is within the 80-word limit.
- I removed one extra claim the AI first added about word counts, because it was not in my notes.
