from django.db import models


class TaskStatus(models.TextChoices):
    TODO = 'todo', 'TODO'
    IN_PROGRESS = 'in_progress','In_progress'
    DONE = 'done', 'Done'
    REJECTD = 'rejected', 'Rejected'
