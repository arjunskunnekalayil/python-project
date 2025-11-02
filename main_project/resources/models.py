from django.db import models
from django.contrib.auth.models import User
from skills.models import Skill

class Resource(models.Model):
    RESOURCE_TYPES = [
        ("book", "Book"),
        ("video", "Video"),
        ("article", "Article"),
        ("course", "Course"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=200)
    skill = models.ForeignKey(Skill, on_delete=models.CASCADE, related_name="resources")
    type = models.CharField(max_length=50, choices=RESOURCE_TYPES)
    link = models.URLField(blank=True, null=True)

    # New fields (Option 2)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="resources")
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
