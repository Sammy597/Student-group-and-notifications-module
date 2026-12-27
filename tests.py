from django.test import TestCase
from types import SimpleNamespace

from accounts.signals import student_registered
from .signals import handle_student_registered

class StudentRegisteredSignalTest(TestCase):
    
    def test_receiver_is_connected_to_signal(self):
        user =SimpleNamespace(id=1, username='teststudent')
        
        responses = student_registered.send(
            sender=self.__class__,
            user=user
        )
        self.assertIn(
            (handle_student_registered,None),
            responses
        )
def test_receiver_accepts_newly_registerd_user(self):
    user =SimpleNamespace(id=1,username='teststudent')
    
    result= handle_student_registered(
        sender=self._class_,
        user=user
    )
    self.assertIsNone(result)
# Create your tests here.
