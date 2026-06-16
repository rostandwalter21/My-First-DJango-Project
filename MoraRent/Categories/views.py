from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import *
from .formCat import *
from django.contrib import messages

# Create your views here.
def category(request):
    cat = Cat.objects.all()
    return render(request, 'category.html', {'cat':cat})


def add_cat(request):
    if request.method == "POST":
        form = CatForm(request.POST, request.FILES)
        if form.is_valid :
            form.save()
            messages.success(request, "Category add successfuly")
            return redirect('category')
        
    else :
        form = CatForm()
    return render(request, 'form.html', {'form':form})


def cat_update(request,id):
    cat = Cat.objects.filter(id=id).first()
    
    if request.method == "POST":
        form = CatForm(request.POST, request.FILES, instance=cat)
        if form.is_valid:
            form.save()
            messages.success(request, "successfuly update")
            return redirect('category')
        
    else :
        form = CatForm(instance=cat)
    return render(request, 'formCat.html', {'form':form, 'cat':cat})

def cat_delete(request,id):
    cat = Cat.objects.filter(id=id).first()
    cat.delete()
    return redirect('category')