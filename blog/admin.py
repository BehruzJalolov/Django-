from django.contrib import admin
from .models import Category, Post, Tag, Comment, Rating



@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ("title", "author", "published_date")
    list_filter = ("category", "tags", "published_date")
    search_fields = ("title", "body")
    ordering = ("-published_date",)

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ("author", "post", "comment")
@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ("post", "value")
@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("name", "slug")