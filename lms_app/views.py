from django.http import HttpResponse
from django.shortcuts import redirect, render

from .form import BookForm, catForm

from .models import *

# Create your views here.
def index(request):
    context={
        'books':book.objects.all(),
        'categories':category.objects.all(),
        'catForm':catForm(),
        'BookForm':BookForm(),
        'allBooks':book.objects.all().count(),
        'available':book.objects.filter(status='available').count(),
        'rented':book.objects.filter(status='rented').count(),
        'sold':book.objects.filter(status='sold').count(),
    }
    if request.method=='POST':
        formResult=BookForm(request.POST,request.FILES)
        if formResult.is_valid():
            formResult.save()
        catResult=catForm(request.POST)
        if catResult.is_valid():
            catResult.save()
    return render(request,'pages/index.html',context)

def update(request,id):
    updated_book=book.objects.get(id=id)
    if request.method=='POST':
        book_save=BookForm(request.POST,request.FILES,instance=updated_book)
        if book_save.is_valid():
            book_save.save()
            return redirect('/')
    else:
        book_save=BookForm(instance=updated_book)
    context={
        'form':book_save
    }
    return render (request,'pages/update.html',context)

def delete(request,id):
    deleted_book=book.objects.get(id=id)
    if request.method=='POST':
        deleted_book.delete()
        return redirect('/')
    return render (request,'pages/delete.html')

def books(request):
    search=book.objects.all()
    title=None
    if 'search_name' in  request.GET:
        title=request.GET['search_name']
        if title:
            search=search.filter(title=title)
    context={
        'books':search
    }
    return render(request,'pages/books.html',context)