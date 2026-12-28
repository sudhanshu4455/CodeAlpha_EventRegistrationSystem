from django.db import models
from django.contrib.auth.models import User

class Event(models.Model):
    title = models.CharField(max_length=150)
    description = models.TextField()
    venue = models.CharField(max_length=200)
    event_date = models.DateTimeField()
    capacity = models.PositiveIntegerField(default=50)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ["event_date"]
    def __str__(self):
        return self.title
    @property
    def available_seats(self):
        return max(0, self.capacity - self.registrations.count())

class Registration(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="registrations")
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="event_registrations")
    registered_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        constraints = [models.UniqueConstraint(fields=["event","user"], name="unique_user_event_registration")]
        ordering = ["-registered_at"]
    def __str__(self):
        return f"{self.user.username} - {self.event.title}"
