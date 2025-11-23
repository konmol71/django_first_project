from django.db import models

# Create your models here.

"""
create table if not exists basemodel (
    created_at datetime now()
);
"""

class BaseModel(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        abstract=True


# admin
# 123