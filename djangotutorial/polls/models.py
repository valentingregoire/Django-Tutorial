import datetime
from typing import override

from django.contrib import admin
from django.db import models
from django.utils import timezone


class Question(models.Model):
    question_text: models.CharField = models.CharField(max_length=120)
    pub_date: models.DateTimeField = models.DateTimeField("date published")

    @admin.display(boolean=True, ordering="pub_date", description="Published recently?")
    def was_published_recently(self):
        return self.pub_date >= timezone.now() - datetime.timedelta(days=1)

    @override
    def __str__(self) -> str:
        return self.question_text


class Choice(models.Model):
    question: models.ForeignKey = models.ForeignKey(Question, on_delete=models.CASCADE)
    choice_text: models.CharField = models.CharField(max_length=200)
    votes: models.IntegerField = models.IntegerField(default=0)

    @override
    def __str__(self) -> str:
        return self.choice_text
