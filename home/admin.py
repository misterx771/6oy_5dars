from django.contrib import admin
from .models import Home, CategoryHome, Client, Contact
# Register your models here.

admin.site.register([Home, Client])

@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ("phone", "email")
    
    def has_add_permission(self, request):
        if Contact.objects.exists():
            return False
        return super().has_add_permission(request)


admin.action(description="Delete")
def soft_delete(modeladmin:admin.ModelAdmin, request, queryset):
    data = queryset.objects.all()
    if request.user.is_superuser:
        pass

@admin.register(CategoryHome)
class CategoryHomeAdmin(admin.ModelAdmin):
    list_display = ["name", "is_active"]
    actions = ["soft_delete"] 