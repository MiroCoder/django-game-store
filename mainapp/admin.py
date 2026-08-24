from django.contrib import admin
from .models import Games, ProfileModel, Review


class GamesAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'genre', 'regular_price', 'release_date', 'company', 'image']
    list_editable = ['name', 'genre', 'regular_price', 'release_date', 'company', 'image']
    list_filter = ['name', 'genre', 'release_date']


class ProfileModelAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'user', 'contact_number')
    filter_horizontal = ('games_lib',)


class ReviewAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'game', 'rating', 'text')
    list_filter = ('rating', 'created_at')
    search_fields = ('user__username', 'game__name')


# Register your models here.
admin.site.register(Games, GamesAdmin)
admin.site.register(ProfileModel, ProfileModelAdmin)
admin.site.register(Review, ReviewAdmin)
