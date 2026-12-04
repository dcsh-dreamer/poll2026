from django.urls import path
from .views import poll_list, PollList, PollView, PollVote

urlpatterns = [
    # path("", poll_list),
    path("", PollList.as_view(), name="pl"),
    path("<int:pk>/", PollView.as_view(), name="pv"), 
    path("vote/<int:oid>/", PollVote.as_view(), name="vote"),
]
