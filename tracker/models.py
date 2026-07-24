from django.db import models
from django.contrib.auth.models import User

class Match(models.Model):
    """
    Stores individual soccer matches, tracking teams, scheduling, and final scores.
    """
    STATUS_CHOICES = [
        ('SCHEDULED', 'Scheduled'),
        ('IN_PLAY', 'In Play'),
        ('FINISHED', 'Finished'),
    ]

    home_team = models.CharField(max_length=100)
    away_team = models.CharField(max_length=100)
    match_date = models.DateTimeField()
    home_score = models.IntegerField(null=True, blank=True)
    away_score = models.IntegerField(null=True, blank=True)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='SCHEDULED')

    class Meta:
        verbose_name_plural = "Matches"

    def __str__(self):
        return f"{self.home_team} vs {self.away_team} ({self.match_date.strftime('%Y-%m-%d')})"


class Prediction(models.Model):
    """
    Links a User to a Match, storing their score prediction and points earned.
    """
    # Foreign keys link this prediction to a specific user and match
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='predictions')
    match = models.ForeignKey(Match, on_delete=models.CASCADE, related_name='predictions')
    
    predicted_home_score = models.IntegerField()
    predicted_away_score = models.IntegerField()
    points_earned = models.IntegerField(default=0)

    class Meta:
        # Prevents a single user from submitting multiple predictions for the same match
        unique_together = ['user', 'match']

    def __str__(self):
        return f"{self.user.username}: {self.predicted_home_score}-{self.predicted_away_score} for {self.match.home_team} vs {self.match.away_team}"
