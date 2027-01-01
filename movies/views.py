from django.shortcuts import render
from .models import Movies_info
# Create your views here.
def create(request):
    if request.POST:
        title=request.POST.get('title')
        year=request.POST.get('year')
        summary=request.POST.get('summary')
        movies_obj=Movies_info(title=title,year=year,summary=summary)
        movies_obj.save()
    return render(request,'create.html')
def edit(request):
    return render(request,'edit.html')
def list(request):
    movies_set = Movies_info.objects.all
    print(movies_set)
    return render(request,'list.html',{'movies': movies_set})
