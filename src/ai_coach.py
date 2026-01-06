from transformers import pipeline
from langchain_community.llms import HuggingFacePipeline
from langchain_core.prompts import PromptTemplate

class AICoach:
    def __init__(self):
        pipe = pipeline(
            task="text2text-generation",
            model="google/flan-t5-base",
            max_length=128
        )

        self.llm = HuggingFacePipeline(pipeline=pipe)

        self.prompt = PromptTemplate(
            input_variables=["exercise", "angle"],
            template=(
                "You are a professional fitness coach.\n"
                "Exercise: {exercise}\n"
                "Joint angle: {angle} degrees\n"
                "Give short, actionable feedback."
            )
        )

    def get_feedback(self, exercise, angle):
        prompt_text = self.prompt.format(
            exercise=exercise,
            angle=round(angle, 2)
        )

        # ✅ NEW LANGCHAIN CALL STYLE
        return self.llm.invoke(prompt_text)
