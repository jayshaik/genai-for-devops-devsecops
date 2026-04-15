from gpt4all import GPT4All
# Load the local LLM model (downloads automatically if not present)
model = GPT4All("orca-mini-3b-gguf2-q4_0.gguf")
# Start an interactive chat session with the model
with model.chat_session() as session:
    print(model.generate(
        prompt="write a deployment YAML file to deploy a container on EKS", 
        max_tokens=1024
    ))