# What is vLLM

vLLM is an open-source library designed for fast and efficient serving of LLMs.

It’s specifically optimized for high-throughput inference, making it popular for deploying language models in production environments.

-> They mean:

Handle many requests per second
Low latency (fast responses)
Efficient GPU/CPU usage

# ---------------------------------------------
Frameworks like:

NVIDIA Triton Inference Server
vLLM

…are built specifically to make inference:

faster
cheaper
scalable
# ---------------------------------------------


# what is inference
inference = using a trained model to make predictions on new data.

# ---------------------------------------------

The key problem vLLM addresses is the significant computational and memory resources LLMs typically require, especially when handling many user requests simultaneously. Traditional methods can be slow and lead to underutilized hardware.

Paged Attention is the core innovation in vLLM.

# ---------------------------------------------

# what is paged attention

During inference in LLMs (like GPT-4), the model stores:

K (Key) + V (Value) tensors for every token generated
This is called the KV cache

👉 Problem:
-> It grows linearly with tokens
-> Memory becomes huge
-> GPU memory gets fragmented
-> You can’t batch efficiently


Paged Attention = a memory management technique for KV cache inspired by OS virtual memory paging

Instead of storing KV cache as one big continuous block:

👉 It breaks KV cache into fixed-size blocks (“pages”)

# ---------------------------------------------

🧠 Core Idea:
-> KV cache is split into pages (chunks of tokens)
-> Pages are stored non-contiguously in GPU memory
-> A mapping table keeps track of where each page lives

🔹 Without vs With Paged Attention
❌ Without (Naive KV Cache)
Needs contiguous memory
Causes:
  -> fragmentation
  -> wasted space
  -> OOM errors
  -> Hard to batch requests with different lengths

✅ With Paged Attention
KV cache stored in small reusable pages
Benefits:
   -> No fragmentation
   -> Dynamic allocation
   -> Efficient batching across requests
   -> Higher GPU utilization

# ---------------------------------------------


vLLM is particularly valuable when we need to serve large models efficiently, as it can significantly improve throughput compared to standard inference methods.