import chainlit as cl
import subprocess

@cl.on_message
async def main(message: cl.Message):
    prompt = message.content

    result = subprocess.run(
        ["ollama", "run", "llama3", prompt],
        capture_output=True,
        text=True
    )

    resposta = result.stdout

    await cl.Message(content=resposta).send()