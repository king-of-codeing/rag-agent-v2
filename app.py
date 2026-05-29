"""
Gradio chat UI with inline citations + expandable Sources panel.
Compatible with Gradio 6.0+
"""
import gradio as gr
from pathlib import Path
from agent_hf import get_agent
from ingest import ingest as run_ingest

# Auto-ingest on first start if index missing
if not Path("chroma_db").exists() or not any(Path("chroma_db").iterdir()):
    print("No index found, running ingestion...")
    run_ingest()


def chat_fn(message):
    agent = get_agent()
    result = agent.ask(message)
    answer = result["answer"]
    sources = result["sources"]

    if sources:
        src_md = "\n\n---\n**Sources**\n"
        for s in sources:
            src_md += (
                f"\n<details><summary>[{s['id']}] {s['source']} - page {s['page']}</summary>\n\n"
                f"> {s['snippet']}\n\n</details>"
            )
        return answer + src_md
    return answer


with gr.Blocks(title="Knowledge Assistant v2") as demo:
    gr.Markdown(
        """
        # Knowledge Assistant - v2 (Citations)
        Ask questions about the uploaded documents. Every answer cites its sources.
        """
    )

    chatbot = gr.Chatbot(height=500)
    msg = gr.Textbox(
        placeholder="Ask anything about your docs... e.g. 'How many leave days?'",
        show_label=False,
        autofocus=True,
    )
    clear = gr.Button("Clear chat")

    def respond(user_msg, history):
        history = history or []
        history.append({"role": "user", "content": user_msg})
        bot_reply = chat_fn(user_msg)
        history.append({"role": "assistant", "content": bot_reply})
        return "", history

    msg.submit(respond, [msg, chatbot], [msg, chatbot])
    clear.click(lambda: ([], ""), None, [chatbot, msg])


if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        show_error=True,
        theme=gr.themes.Soft(),
    )