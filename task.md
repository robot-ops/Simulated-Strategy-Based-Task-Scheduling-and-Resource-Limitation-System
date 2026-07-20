# You are going to develop a backend service responsible for receiving user-submitted **task strategies**, executing them daily, and limiting each user’s resource quota.

### Below is an initial version of code left by a previous engineer.
```
import datetime

users = {
 'alice': {'quota': 3, 'executed': 0},
 'bob': {'quota': 5, 'executed': 0}
}

tasks = [
 {'user': 'alice', 'time': '12:00', 'action': 'sync', 'target': '/data/x'},
 {'user': 'bob', 'time': '12:00', 'action': 'backup', 'target': '/srv/y'},
 {'user': 'alice', 'time': '12:00', 'action': 'delete', 'target': '/tmp/z'},
]

def run():
 now = datetime.datetime.now().strftime('%H:%M')
 for task in tasks:
     if task['time'] == now:
         user = task['user']
         if users[user]['executed'] >= users[user]['quota']:
             print(f"{user} has exceeded quota.")
             continue
         print(f"Executing {task['action']} on {task['target']} for {user}")
         users[user]['executed'] += 1
```

### Although it works, the structure is messy and difficult to extend.

# Refactoring Goals
#### 1. Refactor into class-based / modular design, including:

- User management & quota control module
- Task data model
- Task executor (extensible)
- Scheduling system (simple implementation is fine)

#### 2. Support the following requirements:

- A single user can have multiple tasks simultaneously
- Task parameters should be configurable (e.g., via dictionary input)
- Task execution must include logging (use logging module)