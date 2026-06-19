from django.db.models import Model
from django.db.models.fields import CharField, TextField, DateTimeField


class ContactMessage(Model):
    full_name = CharField(max_length=55)
    phone_number = CharField(max_length=55)
    email = CharField(max_length=155)
    desc = TextField()
    created_at = DateTimeField(auto_now_add=True)
