from django.db import models
from django.utils import timezone

class AgedoutModel(models.Model):
    """Add this in order to implemente safe delete feature."""
    aged_out_at = models.DateTimeField(null=True, editable=False)
    is_agedout = models.BooleanField(default=False, editable=False)

    class Meta:
        abstract = True

    def delete(self, force=False, *args, **kwargs):
        """Implement safe delete feature by aging out the record instead of deleting it."""
        if force:
            super().delete(*args, **kwargs)
        else:
            self.aged_out_at = timezone.now()
            self.is_agedout = True
            self.save()