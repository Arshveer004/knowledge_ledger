from django.db import models

import uuid
class Entry(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    topic = models.CharField(max_length=50)
    source=models.CharField(blank=True,null=True)
    summary = models.TextField()
    confidence_rating = models.IntegerField()
    date_learned = models.DateField()
    created_at= models.DateTimeField(auto_now_add=True)
    updated_at= models.DateTimeField(auto_now=True)