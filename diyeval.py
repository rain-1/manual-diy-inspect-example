from inspect_ai import Task, task
from inspect_ai.dataset import csv_dataset
from inspect_ai.scorer import includes
from inspect_ai.solver import generate, system_message

SYSTEM_MESSAGE = """
Answer with a single word. Write numbers as words rather than numerals.
"""

@task
def diyeval():
    return Task(
        dataset=csv_dataset("diyeval.csv"),
        solver=[system_message(SYSTEM_MESSAGE), generate()],
        scorer=includes(),
    )

