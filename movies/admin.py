
# from django.contrib import admin
# from .models import Category, Movie

# admin.site.register(Movie)

# from django.contrib import admin
# from .models import Movie, Category


from django.contrib import admin
from .models import Movie, Category


admin.site.register(Movie)
admin.site.register(Category)



# @admin.register(Category)
# class CategoryAdmin(admin.ModelAdmin):
#     list_display = ('name',)



# # Register your models here.

# # @admin.register(Category)
# # class CategoryAdmin(admin.ModelAdmin):
# #     list_display = ('name', 'created_at')
# #     search_fields = ('name',)
# #     ordering = ('name',)


# @admin.register(Movie)
# class MovieAdmin(admin.ModelAdmin):
#     list_display = (
#         'title',
#         'category',
#         'owner',
#         'rating',
#         'release_date',
#         'created_at'
#     )

#     list_filter = ('category', 'release_date', 'rating')
#     search_fields = ('title', 'actors', 'description')
#     readonly_fields = ('created_at', 'updated_at')

#     fieldsets = (
#         ('Basic Information', {
#             'fields': ('title', 'description', 'category', 'rating')
#         }),
#         ('Media', {
#             'fields': ('poster', 'youtube_trailer')
#         }),
#         ('Details', {
#             'fields': ('actors', 'release_date')
#         }),
#         ('Ownership', {
#             'fields': ('owner',)
#         }),
#         ('Timestamps', {
#             'fields': ('created_at', 'updated_at')
#         }),
#     )


    # def save_model(self, request, obj, form, change):
    #     if not obj.owner:
    #         obj.owner = request.user
    #     super().save_model(request, obj, form, change)
