import time
from google.adk.evaluation.eval_set import EvalSet
from google.adk.evaluation.eval_case import EvalCase, Invocation
from google.genai.types import Content, Part

def create_invocation(text: str) -> Invocation:
    return Invocation(
        user_content=Content(parts=[Part.from_text(text=text)])
    )

eval_cases = [
    EvalCase(
        eval_id="math_test",
        conversation=[create_invocation("Calculate 15 * 24.")],
        creation_timestamp=time.time()
    ),
    EvalCase(
        eval_id="history_test",
        conversation=[create_invocation("What happened in the year 1066?")],
        creation_timestamp=time.time()
    ),
    EvalCase(
        eval_id="science_test",
        conversation=[create_invocation("What is photosynthesis?")],
        creation_timestamp=time.time()
    ),
    EvalCase(
        eval_id="english_test",
        conversation=[create_invocation("What is a dangling modifier?")],
        creation_timestamp=time.time()
    ),
    EvalCase(
        eval_id="multi_part_test",
        conversation=[create_invocation("Who was Einstein and what is 5+5?")],
        creation_timestamp=time.time()
    )
]

eval_set = EvalSet(
    eval_set_id="school_system_evals",
    name="School System Evaluation",
    description="A baseline evaluation set for the school multi-agent system.",
    eval_cases=eval_cases,
    creation_timestamp=time.time()
)

with open("school_eval_set.json", "w") as f:
    f.write(eval_set.model_dump_json(indent=2))

print("Successfully generated school_eval_set.json!")
