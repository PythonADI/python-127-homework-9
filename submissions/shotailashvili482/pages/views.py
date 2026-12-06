from django.shortcuts import render

def home_view(request):
    return render(request, 'home.html')

def about_view(request):
    context = {"name": "Shota", "city": "Tbilisi", "age": 19}
    return render(request, "about.html", context)

def hobbies_view(request):
    hobbies = [
        {"name": "Citybuilding", "hours": 5},
        {"name": "Gym", "hours": 2},
        {"name": "Sudoku", "hours": 0.5},
    ]
    return render(request, "hobbies.html", {"hobbies": hobbies})