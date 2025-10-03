from django.db import models
from common.models import BaseModel
from proect_manager.models.choices import TaskStatus


class Task(BaseModel):
    title = models.CharField(max_length=255)
    description = models.TextField()
    status = models.CharField(
        max_length=255,
        choices=TaskStatus.choices,
        default=TaskStatus.TODO
    )
    assign_to = models.ForeignKey(
        'accounts.User',
        on_delete = models.SET_NULL,
        null = True,
        related_name = 'task_assign'
    )
    project = models.ForeignKey(
        'Project',
        on_delete = models.CASCADE,
        related_name='task_project'
    )

    class Meta:
        db_table = 'Tasks'
        ordering = ('-created_at',)