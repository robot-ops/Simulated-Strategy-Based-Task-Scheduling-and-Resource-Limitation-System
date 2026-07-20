import logging
from typing import Callable, Dict, Any
from models import Task
from user_manager import UserManager

ActionHandler = Callable[[Task], None]

logger = logging.getLogger(__name__)

class TaskExecutor:
    def __init__(self, user_manager: UserManager) -> None:
        self.user_manager = user_manager
        self._handlers: Dict[str, ActionHandler] = {}
        self._register_default_handlers()

    def register_handler(self, action: str, handler: ActionHandler) -> None:
        """Register a custom action handler to extend task execution capabilities."""
        self._handlers[action] = handler

    def _register_default_handlers(self) -> None:
        def default_action_handler(task: Task) -> None:
            target = task.get_param('target', 'N/A')
            logger.info(f"Executing {task.action} on {target} for {task.username}")

        self._handlers['sync'] = default_action_handler
        self._handlers['backup'] = default_action_handler
        self._handlers['delete'] = default_action_handler

    def execute(self, task: Task) -> bool:
        """Execute task if user has available quota, using logging for status and warnings."""
        if not self.user_manager.has_user(task.username):
            logger.warning(f"User {task.username} not found. Task execution skipped.")
            return False

        if not self.user_manager.consume_quota(task.username):
            logger.warning(f"{task.username} has exceeded quota.")
            return False

        handler = self._handlers.get(task.action)
        if handler:
            handler(task)
        else:
            logger.info(f"Executing {task.action} (default handler) for {task.username} with params {task.params}")

        return True
