# Gen AI in Offline Mode
This project demonstrates how to run a local Large Language Model (LLM) using the GPT4All Python library. It works fully offline and can generate text, code, YAML, logs, and more.

## Prerequisites:
1. Python (3.12.x): Click [here](https://www.python.org/downloads/)
2. pycharm or any IDE: Click [here](https://www.jetbrains.com/pycharm/download/?section=windows) to download

## Tools
1. GPT4ALL: 
    GPT4All runs large language models (LLMs) privately on everyday desktops & laptops.
    No API calls or GPUs required - you can just download the application and get started.
2. Huggingface: 
    AI community where like minded people create/share models and trained for specific purposes.

Note: GPT4ALL uses models that are available in the Huggingface and then runs it on your local desktop/PC.

## Running in PyCharm

1. Install dependencies
2. Open the project in PyCharm
3. Add localgpt.py
4. You can click Run on top of PyCharm

## Output

```
C:\python3143\python.exe C:\Users\jabee\PycharmProjects\PythonProject\src\localgpt.py 
Downloading: 100%|██████████| 1.98G/1.98G [40:02<00:00, 824kiB/s]
Verifying: 100%|██████████| 1.98G/1.98G [00:06<00:00, 313MiB/s]
Failed to load llamamodel-mainline-cuda-avxonly.dll: LoadLibraryExW failed with error 0x7e
Failed to load llamamodel-mainline-cuda.dll: LoadLibraryExW failed with error 0x7e
 Sure, here's an example of a YAML deployment file for deploying a container on Amazon Elastic Kubernetes Service (EKS):

```
apiVersion: apps/v1
kind: Deployment
metadata:
 name: my-app
spec:
 replicas: 3
 selector:
 matchLabels:
 app: my-app
 template:
 type: Kubernetes
 spec:
 containers:
 - name: my-app
 image: mycompany/myapp:latest
 ports:
 - containerPort: 80
```

In this example, the deployment is named `my-app`, and there are three replicas. The selector matches labels on the pods that match `my-app`. The template specifies a Kubernetes configuration, which includes a `containerPort` for the web server to listen on. Finally, the deployment creates a container with the specified image and sets up the necessary networking for the web server to listen on port 80.

```

## How It Works
1. Loads a local LLM (orca-mini-3b)
2. Opens a chat session
3. Sends a prompt to the model
4. Prints the generated output

## Example Models for GPT4ALL:
- Meta-Llama-3-8B-Instruct.Q4_0.gguf (4.7GB)
- gpt4all-falcon-q4_0.gguf (fast, small)
- mistral-7b-instruct-v0.1.Q4_0.gguf (better reasoning)
- orca-mini-3b-gguf2-q4_0.gguf (1.98GB)
- orca-mini-3b.gguf (lightweight)