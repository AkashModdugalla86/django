from django.contrib import admin
from userapp.models import User,UserProfile,Category,product,Course,StudentRecord

admin.site.register(UserProfile)
admin.site.register(User)

admin.site.register(Category)
admin.site.register(product)

admin.site.register(Course)
admin.site.register(StudentRecord)

