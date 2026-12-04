from django.urls import path
from .views import poll_list, PollList, PollView, PollVote, PollCreate

urlpatterns = [
    # path("", poll_list),
    path("", PollList.as_view(), name="pl"),
    path("<int:pk>/", PollView.as_view(), name="pv"), 
    path("vote/<int:oid>/", PollVote.as_view(), name="vote"),
    path("new/", PollCreate.as_view(), name="pc"),  # poll_create
]
