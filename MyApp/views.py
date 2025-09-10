from django.shortcuts import render
from django.http import HttpResponse
from .forms import Facultet


# Create your views here.
# def index(request):
#     return render (request, "index.html")

# def userForm(request):
#     name = request.POST.get("InpName", "Имя")
#     email = request.POST.get("InpEmail", "Почта")
#     date = request.POST.get("InpDate", "Дата")
#     student = request.POST.getlist("student1")
#     return HttpResponse(f"<br>Ваше имя:{name},<br>Ваша почта:{email},<br>Ваша дата:{date},<br>{student}")

def index(request):
    return render (request, "index.html")

def userForm(request):
    name = request.POST.get("name", "Имя")
    cabinet = request.POST.get("cabinet", "Кабинет")
    proverka = request.POST.get("proverka", "Проверка")
    reset = request.POST.get("reset", "Сброс")
    course = request.POST.get("course", "Курс")
    nameCourse = request.POST.get("nameCourse", "Имя курсов")

    return HttpResponse(f"{name},{cabinet},{proverka},{reset},{course},{nameCourse}")
   
def create(request):
    # form = Facultet()
    # return render(request, "create.html", {"form":form})
    if request.method == "POST":
        name = request.POST.get("name")
        hours = request.POST.get("hours")
        return HttpResponse(f"{name},{hours}")
    else:
        usform = Facultet()
        return render (request, "create.html")