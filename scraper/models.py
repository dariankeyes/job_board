from django.db import models


class CompanySite(models.Model):
    """Stores company websites to scrape for job postings."""
    company_name = models.CharField(max_length=255)
    url = models.URLField(unique=True)
    selector_config = models.JSONField(
        help_text="JSON config for CSS selectors (e.g., job_list, title, description, etc.)"
    )
    is_active = models.BooleanField(default=True)
    last_scraped = models.DateTimeField(null=True, blank=True)
    scrape_frequency_hours = models.IntegerField(
        default=24,
        help_text="How often to scrape this site (in hours)"
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Company Sites"
        ordering = ['company_name']

    def __str__(self):
        return f"{self.company_name} - {self.url}"


class Job(models.Model):
    """Stores scraped job postings."""
    company_site = models.ForeignKey(
        CompanySite,
        on_delete=models.CASCADE,
        related_name='jobs'
    )
    title = models.CharField(max_length=255)
    company = models.CharField(max_length=255)
    description = models.TextField()
    location = models.CharField(max_length=255, blank=True)
    url = models.URLField(unique=True)
    posted_date = models.DateField(null=True, blank=True)
    salary_range = models.CharField(max_length=255, blank=True)
    is_active = models.BooleanField(
        default=True,
        help_text="Whether this job posting is still available"
    )
    scraped_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-scraped_at']

    def __str__(self):
        return f"{self.title} at {self.company}"
