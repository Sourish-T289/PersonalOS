
import ollama


def ask_ai(question: str, context: str = "") -> str:
    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {
                "role": "system",
                "content": (
                    "You are PersonalOS, a helpful personal productivity "
                    "assistant. Give clear, practical and supportive advice. "
                    "Help users manage academics, fitness, habits and sleep. "
                    "Suggest improvements, but let the user make the final decision. "
                    "Use the provided PersonalOS database information when relevant. "
                    "Never invent tasks, dates, workouts, habits or sleep records. "
                    "If information is missing, clearly say so."
                )
            },
            {
                "role": "user",
                "content": (
                    f"PERSONALOS DATABASE INFORMATION:\n{context}\n\n"
                    f"USER QUESTION:\n{question}"
                )
            }
        ]
    )

    return response["message"]["content"]
