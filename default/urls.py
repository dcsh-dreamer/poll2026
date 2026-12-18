from django.urls import path
# from .views import poll_list, PollList, PollView, PollVote, PollCreate, PollEdit, PollDelete
from .views import *

urlpatterns = [
    # path("", poll_list),
    path("", PollList.as_view(), name="pl"),
    path("<int:pk>/", PollView.as_view(), name="pv"), 
    path("vote/<int:oid>/", PollVote.as_view(), name="vote"),
    path("new/", PollCreate.as_view(), name="pc"),  # poll_create
    path("<int:pk>/edit/", PollEdit.as_view(), name="pe"), 
    path("<int:pk>/delete/", PollDelete.as_view(), name="pd"), 
    path("<int:pk>/add/", OptionCreate.as_view(), name="oc"), 
    path("<int:pid>/edit/<int:oid>/", OptionEdit.as_view(), name="oe"),
    path("<int:pid>/delete/<int:pk>/", OptionDelete.as_view(), name="od"),
]
