from django.shortcuts import render
from .models import MovieMod
from .form import Movie_Form
# Create your views here.
def index_view(request):
    return render(request,'testapp/ind.html')

def list_mov(request):
    data=MovieMod.objects.all()
    return render(request,'testapp/movlist.html',{'data':data})

def add_mov(request):
    form=Movie_Form()
    if request.method == 'POST':
        form=Movie_Form(request.POST)
        if form.is_valid():
            form.save(commit=True)
        return index_view(request)
    return render(request,'testapp/addmov.html',{'form':form})

def paren(request):
    return render(request,'testapp/parent.html')
        