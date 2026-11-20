from django.db import models

# Create your models here.
class Poll(models.Model):
    subject = models.CharField("投票主題", max_length=32)
    created = models.DateTimeField("建立時間", auto_now_add=True)
    desc = models.TextField("投票說明")

    def __str__(self):
        return "{}){}".format(self.id, self.subject)

class Option(models.Model):
    title = models.CharField("選項文字", max_length=64)
    votes = models.IntegerField("票數", default=0)
    poll_id = models.IntegerField("所屬投票主題")

    def __str__(self):
        return f"[{self.poll_id}]{self.title}"

