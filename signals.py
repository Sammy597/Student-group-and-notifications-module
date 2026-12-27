from django.dispatch import receiver
from accounts.signals import student_registered

@receiver(student_registered)
def handle_student_registered(sender,user,  **kwargs )