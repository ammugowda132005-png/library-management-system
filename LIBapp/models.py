from django.db import models

class Library(models.Model):
    Student_Name = models.CharField()
    Enrollment = models.IntegerField()
    Book_Name = models.CharField()
    Author = models.CharField()
    Issued_Date = models.DateField()
    Expiry_Date = models.DateField()
    Fine = models.IntegerField()

def __str__(self):
    return self.Name
