
import json
import os
from datetime import datetime

from autogen import UserProxyAgent, GroupChat, GroupChatManager

from agents import tutor, quiz_generator, evaluator
from config import llm_config


# STEP 1: CREATE USER PROXY
user_proxy = UserProxyAgent(
    name="Student",
    human_input_mode="NEVER",
    code_execution_config=False,
    is_termination_msg=lambda msg: (
        isinstance(msg.get("content"), str)
        and "TERMINATE" in msg["content"]
    )
)


# STEP 2: CREATE GROUP CHAT
group_chat = GroupChat(
    agents=[
        user_proxy,
        tutor,
        quiz_generator,
        evaluator
    ],
    messages=[],
    max_round=6,
    speaker_selection_method="round_robin"
)


# STEP 3: CREATE GROUP CHAT MANAGER
manager = GroupChatManager(
    groupchat=group_chat,
    llm_config=llm_config
)


# STEP 4: GET STUDENT INPUT
print("\n====================================")
print("   AI ACADEMIC LEARNING ASSISTANT")
print("====================================")

topic = input("\nEnter the academic topic you want to learn: ")

if not topic.strip():
    print("Error: Please enter a valid academic topic.")
    raise SystemExit(1)


# STEP 5: START COLLABORATION
try:
    user_proxy.initiate_chat(
        manager,
        message=(
            f"Teach me about {topic}. "
            "Tutor should explain the topic, "
            "QuizGenerator should create five MCQs, "
            "and Evaluator should review the work "
            "and provide a consolidated learning report. "
            "End the collaboration after the final report."
        )
    )

    # STEP 6: SAVE CONVERSATION LOG
    os.makedirs("logs", exist_ok=True)

    filename = datetime.now().strftime(
        "conversation_%Y%m%d_%H%M%S.txt"
    )

    log_path = os.path.join("logs", filename)

    with open(log_path, "w", encoding="utf-8") as file:
        file.write("AI ACADEMIC LEARNING ASSISTANT\n")
        file.write("=" * 45 + "\n\n")

        file.write(f"Topic: {topic}\n\n")

        file.write("AGENT CONVERSATION LOG\n")
        file.write("=" * 45 + "\n\n")

        file.write(
            json.dumps(
                group_chat.messages,
                indent=4,
                ensure_ascii=False,
                default=str
            )
        )

    print(f"\nConversation log saved: {log_path}")

except Exception as e:
    print("\nAn error occurred during collaboration:")
    print(e)
