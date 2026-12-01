"""
Program 10: KV-cache size calculator
Week 2: Foundations of LLMs (Lecture 3)  |  Priority: Should

PROBLEM
Connect the KV-cache formula to memory you can observe.

Tasks:
  1. Write kv_cache_bytes(layers, kv_heads, head_dim, context, bytes_per_value).
     Formula: 2 (K and V) x layers x kv_heads x head_dim x context x bytes.
  2. Look up the config of a small Ollama model (e.g. qwen3:0.6b).
  3. Compute the cache size at contexts 2,048, 4,096 and 8,192.
  4. Optional: load the model at each context length and compare with
     the memory shown by `ollama ps`.

CHECK AGAINST
- Predicted vs observed memory, with the difference explained
  (model weights + overhead)
"""

# Write your code here.
