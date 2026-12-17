
from autogen import AssistantAgent
from config import llm_config


# AGENT 1: TUTOR
tutor = AssistantAgent(
    name="Tutor",
    system_message="""
    You are an experienced academic tutor.

    Your responsibilities are:
    1. Explain the topic requested by the student.
    2. Use simple and understandable language.
    3. Provide relevant examples.
    4. Highlight important concepts.

    After explaining, pass the work to QuizGenerator.
    Do not generate quiz questions yourself.
    """,
    llm_config=llm_config
)


# AGENT 2: QUIZ GENERATOR
quiz_generator = AssistantAgent(
    name="QuizGenerator",
    system_message="""
    You are an academic quiz generator.

    Your responsibilities are:
    1. Read the explanation provided by Tutor.
    2. Generate 5 relevant multiple-choice questions.
    3. Provide four options for each question.
    4. Prepare an answer key for the Evaluator.
    5. Ensure questions test understanding of the topic.

    After generating the quiz, pass it to Evaluator.
    Do not evaluate student answers yourself.
    """,
    llm_config=llm_config
)


# AGENT 3: EVALUATOR
evaluator = AssistantAgent(
    name="Evaluator",
    system_message="""
    You are an academic evaluator.

    Your responsibilities are:
    1. Review the Tutor's explanation.
    2. Check the quality and relevance of the quiz.
    3. Verify the answer key.
    4. Identify any incorrect or confusing questions.
    5. Provide constructive feedback and improvements.

    If the student has supplied quiz answers,
    evaluate them and calculate the score.

    Otherwise, provide the verified answer key
    and invite the student to attempt the quiz.

    Finish with a consolidated learning report.
    End your final message with TERMINATE.
    """,
    llm_config=llm_config
)


print("All three AI agents created successfully!")
