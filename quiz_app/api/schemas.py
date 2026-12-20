from pydantic import BaseModel, Field, model_validator


class QuestionSchema(BaseModel):
    question_title: str
    question_options: list[str] = Field(min_length=4, max_length=4)
    answer: str = Field(strict=True)

    def check_options(self):
        options = set(self.question_options)
        if len(options) != 4:
            raise ValueError(
                "Four different response options are required."
            )

    @model_validator(mode="after")
    def validate_answer(self):
        self.check_options()

        if self.answer not in self.question_options:
            raise ValueError(
                "The answer must be one of the available options."
            )
        return self
    

class QuizSchema(BaseModel):
    title: str
    description: str
    questions: list[QuestionSchema] = Field(min_length=10, max_length=10)