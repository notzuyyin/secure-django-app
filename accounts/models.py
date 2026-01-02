from django.db import models

class InventoryItem(models.Model):
    name = models.CharField(max_length=200) # Input validation: limits length [cite: 95]
    quantity = models.IntegerField()
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name