from django.contrib import admin
from .models import Profile


# register profile model in admin panel
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'reputation', 'join_date')


# register model
admin.site.register(Profile, ProfileAdmin)