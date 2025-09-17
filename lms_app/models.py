from django.db import models

# Create your models here.
class category(models.Model):
    def __str__(self):
        return self.name
    name=models.CharField(max_length=50)
class book(models.Model):
    def __str__(self):
        return self.title
    status_book=[
        ('available','available'),
        ('sold','sold'),
        ('rented','rented')
    ]

    title=models.CharField(max_length=250)
    author=models.CharField(max_length=250,null=True,blank=True)
    photo_book=models.ImageField(upload_to='photos/%y/%m/%d',null=True,blank=True)
    photo_author=models.ImageField(upload_to='photos/%y/%m/%d',null=True,blank=True)
    price=models.DecimalField(decimal_places=2,max_digits=5,null=True,blank=True)
    rented_price_day=models.DecimalField(decimal_places=2,max_digits=5,null=True,blank=True,default=0)
    rented_period=models.IntegerField(null=True,blank=True,default=0)
    total_rented_price=models.DecimalField(decimal_places=2,max_digits=5,null=True,blank=True,default=0)
    active=models.BooleanField(default=True)
    status=models.CharField(choices=status_book,max_length=50,null=True,blank=True)
    category=models.ForeignKey(category,on_delete=models.PROTECT,null=True,blank=True)
