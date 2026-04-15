# 1. Foundations of AI & ML

## 1.1 Artificial Intelligence (AI)
AI is the field of building systems that can perform tasks that normally require human intelligence - such as reasoning, pattern recognition, decision‑making, or language understanding.

### Example:
* A chatbot that answers cloud troubleshooting questions
* Anomaly detection that flags unusual CPU spikes
* A recommendation engine suggesting CI/CD optimizations 

## 1.2 Machine Learning (ML)
ML is a subset of AI where systems learn patterns from data instead of being explicitly programmed.

### Example:
* Feeding historical logs into a model so it learns to classify errors vs warnings
* Training a model on deployment metrics to predict failures

## 1.3 Types of Machine Learning Algorithms
### A. Supervised Learning
The model learns from labeled data (input + correct output).

### Examples

* Predicting whether a deployment will fail (label: success/failure)
* Classifying log entries (label: error/warning/info)
* Common Algorithms
* Linear Regression
* Logistic Regression
* Random Forest
* Support Vector Machines
* Neural Networks

### B. Unsupervised Learning
The model finds patterns in unlabeled data.

### Examples

* Clustering similar log patterns
* Detecting anomalies in CPU usage
* Common Algorithms
* K‑Means Clustering
* DBSCAN
* PCA (Principal Component Analysis)

### C. Reinforcement Learning
The model learns by interacting with an environment and receiving rewards.

### Examples

* Auto‑scaling decisions based on reward signals
* Optimizing CI/CD pipeline execution order
* Common Algorithms
* Q‑Learning
* Deep Q Networks (DQN)
* Policy Gradient Methods

## 1.4 What is a Model?
A model is the mathematical representation of patterns learned from data.
It takes input → processes it → produces output.

### Example
* Input: “Pod CrashLoopBackOff error logs”
* Model: LLM trained on millions of logs
* Output: “Root cause: missing environment variable”

In generative AI, the “model” is usually a Large Language Model (LLM) like GPT‑4, Llama, or Claude.

## 1.5 What Are Tokens?
Tokens are the smallest units of text that a model processes.
They can be:
* Words
* Sub‑words
* Characters
* Punctuation

### Example
Sentence:
** “Deployments are failing due to timeout.” **

Possible tokens:
`["Deploy", "ments", "are", "failing", "due", "to", "timeout", "."]`

LLMs don’t read text like humans — they read tokens.

## 1.6 What Are Embeddings?
Embeddings are numerical vector representations of tokens, sentences, or documents.
They capture meaning, context, and relationships.

### Example
* “Pod” and “container” will have embeddings close together
* “Error” and “failure” will be similar
* “CPU” and “memory” will be related but not identical

Embeddings allow models to understand semantic meaning.

## 1.7 How Tokens and Embeddings Work Together (Process)
Step‑by‑Step Flow
1. Input text  
→ “Kubernetes pod is restarting repeatedly”

2. Tokenization  
→ ["Kubernetes", "pod", "is", "restart", "ing", "repeatedly"]

3. Embedding lookup  
Each token is converted into a vector like:

0.12, −0.44,0.88,..

4. Transformer layers process embeddings

    * Attention mechanism
    * Context understanding
    * Pattern recognition

5. Model predicts next tokens  
→ “due to CrashLoopBackOff”

6. Output text is generated

This is the core of how LLMs “understand” and “generate” language.

# 2. Prompt Engineering (Expanded Version)
## 2.1 Definition
Prompt Engineering is the practice of designing clear, structured instructions that guide AI models to produce accurate, reliable, and context‑aware outputs.

It’s essentially teaching the model how to think for a specific task.

## 2.2 Key Aspects of Prompt Engineering
### A. Clarity
The model performs better when the instructions are unambiguous.

### B. Context
Providing logs, configs, or background improves accuracy.

### C. Constraints
Define output format, tone, or structure.

### D. Examples
Few‑shot prompting improves reliability.

### E. Role Assignment
Telling the model “Act as a DevOps engineer” changes its reasoning style.

## 2.3 Prompt Engineering Strategies
### 1. Role Prompting
Tell the model who it should be.

### Example
“Act as a Senior SRE. Analyze the following Kubernetes logs…”

### 2. Chain‑of‑Thought Prompting
Ask the model to reason step‑by‑step.

### Example
“Explain your reasoning step‑by‑step before giving the final answer.”

### 3. Context Injection
Provide relevant information.

### Example
“Here is the Terraform plan output. Identify the root cause of the failure.”

### 4. Constraint‑Based Prompting
Force structure.

### Example
“Respond only in JSON with fields: root_cause, severity, recommendation.”

### 5. Few‑Shot Prompting
Give examples of desired output.

### Example
Input: log snippet
Output: structured analysis

### 6. Error‑Handling Prompts
Tell the model what to do when unsure.

### Example
“If information is missing, ask clarifying questions instead of guessing.”

### 7. Multi‑Step Task Decomposition
Break complex tasks into smaller steps.

### Example

Summarize logs
Identify anomalie
Suggest remediation