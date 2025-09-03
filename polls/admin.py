from django.contrib import admin

from .models import Question, Choice

admin.site.register(Question) # Registering question
admin.site.register(Choice)   # Registering choice