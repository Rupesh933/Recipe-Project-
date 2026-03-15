from django.shortcuts import render, redirect
from .models import *
from django.http import HttpResponse
# Create your views here.


def recipes(request):
    if request.method == "POST":
        data = request.POST
        receipe_name = data.get('receipe_name')
        receipe_description = data.get('receipe_description')
        receipe_image = request.FILES.get('receipe_image')

        print(f"Name: {receipe_name}")
        print(f"Description: {receipe_description}")
        print(f"Image: {receipe_image}")
        print(f"Image type: {type(receipe_image)}")

        if receipe_name and receipe_description and receipe_image:
            Receipe.objects.create(
                receipe_name = receipe_name,
                receipe_description = receipe_description,
                receipe_image = receipe_image,
            )
            print(f"Successfully saved: {receipe_name}")
        else:
            print("Error: Missing name, description, or image file")

        return redirect('/recipes/')
    
    queryset = Receipe.objects.all().order_by('-id')

    # ------------- Searching part -----------
    search_query = request.GET.get('search', '').strip()
    if search_query:
        print(f"Search query: {search_query}")
        queryset = queryset.filter(receipe_name__icontains=search_query)

    context = {'receipe': queryset}

    return render(request, 'vege/recipe.html', context)


def delete_recipe(request, id):
    queryset = Receipe.objects.get(id = id)
    queryset.delete()
    return redirect('/recipes/')
    # return HttpResponse("Hello")

def update_recipe(request, id):
    queryset = Receipe.objects.get(id = id)

    if request.method == "POST":
        data = request.POST
        receipe_name = data.get('receipe_name')
        receipe_des = data.get('receipe_description')
        receipe_image = request.FILES.get('receipe_image')

        queryset.receipe_name = receipe_name
        queryset.receipe_des = receipe_des

        if receipe_image: 
            queryset.receipe_image = receipe_image
        
        queryset.save()
        return redirect('/recipes/')

    context = {'receipe': queryset}
    return render(request, "vege/update_recipe.html", context)