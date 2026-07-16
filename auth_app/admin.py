from django.contrib import admin
from .models import KanMindUser

@admin.register(KanMindUser)
class KanMindUserAdmin(admin.ModelAdmin):
    list_display = ("id", "fullname", "email", "user_id")
