from django.db import models


class FamilyLink(models.Model):
    mother_email = models.EmailField()
    child_email = models.EmailField(unique=True)
    mother_name = models.CharField(max_length=120, blank=True)
    child_name = models.CharField(max_length=120, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ["-updated_at"]

    def __str__(self) -> str:
        return f"{self.mother_email} <-> {self.child_email}"
