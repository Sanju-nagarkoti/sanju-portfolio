
from django.contrib import admin
from .models import Contact, Skill, Project


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'subject', 'created_at')
    search_fields = ('name', 'email', 'subject')
    list_filter = ('created_at',)


admin.site.register(Skill)
admin.site.register(Project)
