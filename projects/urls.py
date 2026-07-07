from django.urls import path

from . import views


app_name = "projects"

urlpatterns = [
    path("", views.project_list, name="list"),
    path("create/", views.project_create, name="create"),
    path("<int:pk>/", views.project_detail, name="detail"),
    path("<int:pk>/edit/", views.project_edit, name="edit"),
    path("<int:pk>/join/", views.project_join_request, name="join_request"),
    path("<int:pk>/requests/", views.project_requests_inbox, name="requests_inbox"),
    path("<int:pk>/requests/<int:req_id>/<str:decision>/", views.project_request_decide, name="request_decide"),
    path("<int:pk>/posts/", views.project_discussion_post, name="discussion_post"),
    path("<int:pk>/milestones/", views.project_milestone_create, name="milestone_create"),
    path("<int:pk>/milestones/<int:milestone_id>/", views.project_milestone_update, name="milestone_update"),
    path("<int:pk>/milestones/<int:milestone_id>/delete/", views.project_milestone_delete, name="milestone_delete"),
]