from django.contrib import admin
from .models import Account
from django.contrib.auth.admin import UserAdmin

class AccountAdmin(UserAdmin):
    list_display = ('email', 'username', 'first_name', 'last_name', 'is_admin', 'is_staff')
    list_display_links = ('email', 'username')
    readonly_fields = ('date_joined', 'last_login', 'password')
    ordering = ('-date_joined',) 

    filter_horizontal = ()
    list_filter = ()
    fieldsets = ()

admin.site.register(Account, AccountAdmin)
# Register your models here.