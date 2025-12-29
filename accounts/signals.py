from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import User

@receiver(post_save, sender=User)
def user_created_email(sender, instance, created, **kwargs):
    if created:
        send_mail(
            'Account Created',
            'Your account has been created successfully.wellcom pradeep tech company :-)',
            'pradeep.deep.prasad123@gmail.com',
            [instance.email],
        )
