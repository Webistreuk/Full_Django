from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect, HttpResponsePermanentRedirect,HttpResponseNotFound, HttpResponseBadRequest, HttpResponseForbidden, JsonResponse
from django.core.serializers.json import DjangoJSONEncoder
from .models import Author, Book
from django.db.models import Count
from .forms import RegistrationForm

# def index(request):
#     return HttpResponse("Главная")

# def about(request):
#     return HttpResponse("О сайте")

# def contact(request):
#     return HttpResponse("Контакты")

# def index(request):
#     return HttpResponse("<h2>Главная</h2>")

# def about(request):
#     return HttpResponse("<h2>О сайте</h2>")

# def contact(request):
#     return HttpResponse("<h2>Контакты</h2>")

# def about(request, name, age):
#     return HttpResponse(f'''
#             <h2>О пользователе</h2>
#             <p>Имя: {name}</p>
#             <p>Возраст: {age}</p>
#     ''')

# def index(request):
#     host = request.META['HTTP_HOST']
#     user_agent = request.META['HTTP_USER_AGENT']
#     path = request.path

#     return HttpResponse(f'''
#         <p>Host: {host}</p>
#         <p>Path: {path}</p>
#         <p>User-agent: {user_agent}</p>
#     ''')

# def index(request):
#     return HttpResponse('Hello METANIT.COM', headers={'SecretCode': '214325221411'})

# def index(request):
#     return HttpResponse('Произошла ошибка', status=400, reason='Incorrect data')

# def index(request):
#     return HttpResponse('<h1>Hello</h1>', content_type='text/plain', charset='utf-8')

# def index(request):
#     return HttpResponse('<h2>Главная</h2>')

# def user(request, name, age):
#     return HttpResponse(f'<h2>Name: {name} Age: {age}</h2>')

# def user(request, name='Undefined', age=0):
#     return HttpResponse(f'<h2>Name: {name} Age: {age}</h2>')

# def index(request):
#     return HttpResponse("Главная страница")

# def products(request):
#     return HttpResponse('Список товаров')

# def new(request):
#     return HttpResponse('Новые товары')

# def top(request):
#     return HttpResponse('Наиболее популярные товары')

# def products(request, id):
#     return HttpResponse(f'Товар {id}')


# def comments(request, id):
#     return HttpResponse(f'Комментарий о товаре {id}')

# def questions(request, id):
#     return HttpResponse(f'Вопросы о товаре {id}')

# def index(request):
#     return HttpResponse('<h2>Главная</h2>')

# def user(request):
#     age = request.GET.get('age')
#     name = request.GET.get('name')
#     return HttpResponse(f'<h2>Имя: {name} Возраст: {age}</h2>')

# def user(request):
#     age = request.GET.get('age', 0)
#     name = request.GET.get('name', 'Undefined')
#     return HttpResponse(f'<h2>Имя: {name} Возраст: {age}</h2>')


# def index(request):
#     return HttpResponse('Index')

# def about(request):
#     return HttpResponse('About')

# def contact(request):
#     return HttpResponseRedirect('/about') # Временная переадресация

# def details(request):
#     return HttpResponsePermanentRedirect # Постоянная переадресация


# def index(request, id):
#     people = ['Tom', 'Bob', 'Sam']
#     if id in range(0, len(people)):
#         return HttpResponse(people[id])\
    
#     else:
#         return HttpResponse('Not Found')
    
# def access(request, age):
#     if age not in range(1, 111):
#         return HttpResponseBadRequest('Некорректные данные')
    
#     if(age>17):
#         return HttpResponse("Доступ разрешен")
    
#     else:
#         return HttpResponseForbidden('Доступ заблокирован: недостаточно лет')
    

# def index(request):
#     return JsonResponse({'name': 'Robert', "age": 38})

# def index(request):
#     robert = Person('Robert', 17)
#     return JsonResponse(robert, safe=False, encoder=PersonEncoder) # Указываем сериализатор



# class Person:

#     def __init__(self, name, age):
#         self.name = name
#         self.age = age


# class PersonEncoder(DjangoJSONEncoder): # Наш сериализатор
#     def default(self, obj):
#         if isinstance(obj, Person):
#             return {'name': obj.name, 'age': obj.age}
        
#         return super().default(obj) # Возращает сериализованный объект

 

# def set(request):
#     username = request.GET.get('username', 'Undefined')
#     response = HttpResponse(f"Hello {username}")
#     response.set_cookie('username', username)
#     return response

# def get(request):
#     username = request.COOKIES["username"]
#     return HttpResponse(f'Hello {username}')


# def index(request):
#     data = {'header': 'Hello Django', 'message': 'Welcome to party'}
#     return render(request, 'index.html', context=data)

# def index(request):
#     header = 'Данные пользователя'
#     langs = ['Python', 'Java', 'C#']
#     user = {'name': 'Tom', 'age': 23}
#     address = ('Абрикосовая', 23, 45)

#     data = {'header': header, 'langs': langs, 'user': user, 'address': address}
#     return render(request, 'index.html', context=data)

# def index(request):
#     return render(request, 'index.html', context={'body': '<h1> Hi Yan </h1>'})

# def index(request):
#     data = {'a': 5, 'b': 0}
#     return render(request, 'index.html', context=data)


# def index(request):
#     langs = ['Python', 'JavaScript', 'Java', 'C#', 'C++']
#     return render(request, 'index.html', context={'langs': langs})

# def index(request):
#     return render(request, 'index.html')

# def userForm(request):
#     name = request.POST.get('InpName', 'Poshel von!!!1')
#     date = request.POST.get('UserDate')
#     email = request.POST.get('InpEmail')
#     student = request.POST.getlist("stud")
#     return HttpResponse(f'{name}, {date}, {email}, {student}')


def run_queries():
    queries = [
        ("Книги Толстого", Book.objects.filter(author__name="Лев Толстой").values_list('title', flat=True)),
        ("Книги по авторам", Author.objects.annotate(count=Count('book')).values_list('name', 'count')),
        ("Доступные книги", Book.objects.filter(is_available=True).values_list('title', flat=True)),
        ("Книги после 1950", Book.objects.filter(published_year__gt=1950).values_list('title', 'published_year')),
        ("Авторы с недоступными книгами", Author.objects.filter(book__is_available=False).distinct().values_list('name', flat=True))
    ]
    
    for title, result in queries:
        print(f"{title}: {list(result)}")


def work():
    actions = [
        lambda: Book.objects.create(author=Author.objects.get(name="Лев Толстой"), title="Воскресение", published_year=1899),
        lambda: [Book.objects.create(author=Author.objects.create(name="Антон Чехов"), **book) for book in [
            {"title": "Вишнёвый сад", "published_year": 1904}, {"title": "Три сестры", "published_year": 1901}]],
        lambda: Book.objects.filter(title="Старик и море").update(author=Author.objects.get(name="Антон Чехов")),
        lambda: Author.objects.get(name="Эрнест Хемингуэй").delete()
    ]
    [action() for action in actions]


def register(request):
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            data = form.cleaned_data
            return render(request, 'success.html', {'data': data})
    else:
        form = RegistrationForm()
    
    return render(request, 'register.html', {'form': form})