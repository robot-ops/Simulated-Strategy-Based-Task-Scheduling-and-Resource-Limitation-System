import logging
import datetime
from models import Task
from user_manager import UserManager
from executor import TaskExecutor
from scheduler import Scheduler

# Configure standard logging format
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s [%(levelname)s] %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def create_system() -> tuple[UserManager, TaskExecutor, Scheduler]:
    user_manager = UserManager()
    user_manager.register_user('alice', quota=3)
    user_manager.register_user('bob', quota=5)

    executor = TaskExecutor(user_manager)
    scheduler = Scheduler(executor)

    # Add initial strategy tasks
    initial_tasks = [
        Task(username='alice', scheduled_time='12:00', action='sync', params={'target': '/data/x'}),
        Task(username='bob', scheduled_time='12:00', action='backup', params={'target': '/srv/y'}),
        Task(username='alice', scheduled_time='12:00', action='delete', params={'target': '/tmp/z'}),
    ]
    scheduler.add_tasks(initial_tasks)

    return user_manager, executor, scheduler

def run(simulated_time: str = '12:00'):
    logging.info(f"Running task scheduler for time: {simulated_time}")
    _, _, scheduler = create_system()
    scheduler.run_due_tasks(now=simulated_time)

if __name__ == '__main__':
    run()