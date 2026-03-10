from django.urls import path
from todo_app import views

urlpatterns = [
    path("get/", views.get_todos),
    path("create/", views.post_todos),
    path("update/<int:id>/", views.update_todos),
    path("delete/<int:id>/", views.delete_todos)
]