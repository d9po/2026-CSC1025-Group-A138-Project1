from django.db import models
import datetime
# Create your models here.
class Author(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    affiliation = models.CharField(   
        max_length=200,
        blank=True,
        help_text="Organisation or institution (optional)"
    )
    email = models.EmailField(blank=True)

    def __str__(self):
        return f"{self.first_name} {self.last_name}"
    
class Page(models.Model):
    title = models.CharField(max_length=60)
    permalink = models.CharField(max_length=12, unique=True)
    update_date = models.DateTimeField('Last Updated')
    create_date = models.DateField('First Published', default = datetime.date.today)
    bodytext = models.TextField('Page Content', blank=True)
    authors = models.ManyToManyField(
        Author,
        related_name='pages',
        blank=True,
        help_text="Select one or more authors for this page"
    )
    def __str__(self):
        return self.title