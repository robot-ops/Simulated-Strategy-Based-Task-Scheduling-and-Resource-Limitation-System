import datetime
from typing import List, Optional
from models import Task
from executor import TaskExecutor

class Scheduler:
    def __init__(self, executor: TaskExecutor) -> None:
        self.executor = executor
        self.tasks: List[Task] = []

    def add_task(self, task: Task) -> None:
        self.tasks.append(task)

    def add_tasks(self, tasks: List[Task]) -> None:
        self.tasks.extend(tasks)

    def run_due_tasks(self, now: Optional[str] = None) -> int:
        if now is None:
            now = datetime.datetime.now().strftime('%H:%M')

        executed_count = 0
        for task in self.tasks:
            if task.scheduled_time == now:
                if self.executor.execute(task):
                    executed_count += 1

        return executed_count
