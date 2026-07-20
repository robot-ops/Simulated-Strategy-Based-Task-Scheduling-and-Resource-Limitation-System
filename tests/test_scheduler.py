import unittest
import logging
from models import User, Task
from user_manager import UserManager
from executor import TaskExecutor
from scheduler import Scheduler

class TestTaskSchedulingSystem(unittest.TestCase):
    def setUp(self):
        logging.basicConfig(level=logging.INFO)
        self.user_manager = UserManager()
        self.user_manager.register_user('alice', quota=2)
        self.user_manager.register_user('bob', quota=5)
        self.executor = TaskExecutor(self.user_manager)
        self.scheduler = Scheduler(self.executor)

    def test_single_user_multiple_tasks(self):
        # Alice has two tasks at 12:00
        t1 = Task(username='alice', scheduled_time='12:00', action='sync', params={'target': '/data/x'})
        t2 = Task(username='alice', scheduled_time='12:00', action='delete', params={'target': '/tmp/z'})
        self.scheduler.add_tasks([t1, t2])

        executed = self.scheduler.run_due_tasks(now='12:00')
        self.assertEqual(executed, 2)
        alice = self.user_manager.get_user('alice')
        self.assertEqual(alice.executed, 2)

    def test_quota_exceeded(self):
        # Alice quota is 2
        tasks = [
            Task(username='alice', scheduled_time='12:00', action='sync', params={'target': '/data/1'}),
            Task(username='alice', scheduled_time='12:00', action='sync', params={'target': '/data/2'}),
            Task(username='alice', scheduled_time='12:00', action='sync', params={'target': '/data/3'}),
        ]
        self.scheduler.add_tasks(tasks)

        with self.assertLogs('executor', level='WARNING') as cm:
            executed = self.scheduler.run_due_tasks(now='12:00')

        self.assertEqual(executed, 2)  # Third task blocked due to quota
        self.assertTrue(any("alice has exceeded quota" in log for log in cm.output))

    def test_configurable_params_and_custom_handler(self):
        custom_called = []

        def custom_handler(task: Task):
            custom_called.append(task.get_param('custom_key'))

        self.executor.register_handler('custom_action', custom_handler)

        t = Task(
            username='bob',
            scheduled_time='14:00',
            action='custom_action',
            params={'custom_key': 'hello_world'}
        )
        self.scheduler.add_task(t)

        executed = self.scheduler.run_due_tasks(now='14:00')
        self.assertEqual(executed, 1)
        self.assertEqual(custom_called, ['hello_world'])


if __name__ == '__main__':
    unittest.main()
