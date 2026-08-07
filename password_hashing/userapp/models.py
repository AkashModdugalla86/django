from django.db import models

class Student(models.Model):
    Username=models.CharField(max_length=200)
    Email=models.EmailField()
    Password=models.CharField(max_length=100)
    
    def __str__(self):
        return self.Username
  
  
  
  
    
    
class User(models.Model):
    name=models.CharField(max_length=200)
    email=models.EmailField()
    phone=models.PositiveBigIntegerField()
    password=models.CharField(max_length=100)
    
    def __str__(self):
        return self.name

    
class UserProfile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE) #CASCAD means a chain, if user deleted automatically profile also deleted
    bio=models.TextField()# one to one relationship in ORM
    address=models.TextField()
    dob=models.DateField()
    
    def __str__(self):
        return f"profile of {self.user.name}" 
  
  
    
  
    
class Category(models.Model):
    category=models.CharField(max_length=100)

    def __str__(self):
        return self.category

class product(models.Model):
    category=models.ForeignKey(Category,on_delete=models.CASCADE)# one to  many relationship in ORM
    Name=models.CharField(max_length=200)
    price= models.DecimalField(max_digits=10,decimal_places=2)
    
    def __str__(self):
        return self.Name
        
    
    
        
class Course(models.Model):
    name=models.CharField(max_length=200)
    
    def __str__(self):
        return self.name   
class StudentRecord(models.Model):
    Course=models.ManyToManyField(Course)
    name=models.CharField(max_length=200)
    
    def __str__(self):
        return self.name