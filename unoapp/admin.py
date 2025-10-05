from django.contrib import admin
from .models import club, clubReview, TeamCretificate, store

# Inline review model for club
class teamReviewinline(admin.TabularInline):
    model = clubReview
    extra = 2

class clubadmin(admin.ModelAdmin):
    list_display = ('name', 'type', 'date_added')
    inlines = [teamReviewinline]

class storeAdmin(admin.ModelAdmin):
    list_display = ('name', 'location')
    filter_horizontal = ('team_varities',)  

class teamcertificateAdmin(admin.ModelAdmin):
    list_display = ('certificate_number',)  
admin.site.register(club, clubadmin)
admin.site.register(store, storeAdmin)
admin.site.register(TeamCretificate, teamcertificateAdmin)
