from django.conf import settings
from django.db import models

class StudentGroup(models.Model):
name = models.CharField(max_length=150)
description= models.TextField(blank=True)

created_by = models.ForeignKey(
    settings.AUTH_USER_MODEL,
    on_delete=models.PROTECT,
related_name='created_student_groups'
)

created_at= models.DateTimeField(auto_now_add=True)

def __str__(self):
    return self.name

class GroupMemership(models.Model):
    
    class Role(models.TextChoices):
        ADMIN = 'admin','Admin'
        MEMBER = 'member','Member'
        
    class Status(models.TextChoices):
        PENDING ='pending','Pending'
        ACTIVE ='active','Active'
        REJECTED ='rejected','Rejected'
        
    group = models.ForeignKey(
        StudentGroup,
        on_delete=models.CASCADE,
        related_name='group_memberships'
    )

    role =models.CharField(
        max_length=10,
        choices=Role.Choices,
        default=Role.MEMBER
    )
    
    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )
    
    joined_at = models.DateTimeField(auto_now_add=True)
    
class Meta:
    constraints =[
        models.UniqueConstraint(
            fields=['group','user'],
            name='unique_group_membership'
        )
    ]
def __str__(self):
    return f' {self.user} -{self.group}'
