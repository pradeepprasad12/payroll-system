from django.db.models.signals import post_save
from django.dispatch import receiver
from django.core.mail import send_mail
from .models import Payroll

@receiver(post_save, sender=Payroll)
def payroll_email(sender, instance, created, **kwargs):
    if created:
        send_mail(
            'Payroll Generated',
            f'Salary for {instance.month} generated.',
            'admin@payroll.com',
            [instance.employee.email],
        )
