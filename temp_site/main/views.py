from django.shortcuts import render

# Create your views here.
def home_view(request):
    data = {
        "blog_name": "TechBlog",
        "description": "Найкращі статті про технології та програмування"
    }
    return render(request, "main/home.html", context=data) # тут_передати_шлях_до_шаблона

# Перевірка досвіду користувача (через POST форму)
def check_experience(request):
    experience_years = None
    if request.method == 'POST':
        # Отримуємо число років досвіду з форми, якщо не передано — беремо 0
        experience_years = int(request.POST.get('years', 0))
    return render(request, "main/experience.html", {"years": experience_years})

# Відображення списку популярних постів
def popular_posts(request):
    posts_data = [
        {"title": "Вивчаємо Python", "views": 1520},
        {"title": "Django для початківців", "views": 980},
        {"title": "JavaScript ES6", "views": 1340},
        {"title": "React Hooks", "views": 760},
        {"title": "Machine Learning", "views": 2100},
    ]

    context = {
        "blog_title": "Популярні статті TechBlog",
        "posts": posts_data,
    }
    return render(request, "main/popular.html", context)


def student(request):
    context = {
            'student_name': 'Марія Іванова',
            'age': 16,
            'grade': 11,
            'subjects': ['Математика', 'Фізика', 'Програмування', 'Англійська'],
            'average_score': 4.8,
            'is_honor_student': True
        }
    return render(request, "main/student.html", context)

def wheater(request):
    context = {
        'city': 'Київ',
        'temperature': 18,
        'humidity': 65,
        'conditions': ['Сонячно', 'Вітряно'],
        'forecast': [
            {'day': 'Завтра', 'temp': 20},
            {'day': 'Післязавтра', 'temp': 15},
            {'day': 'Четвер', 'temp': 22}
        ]
    }
    return render(request, "main/wheater.html", context)

def about_view(request):
        context = {
        'about_people': 'Наша компанія вже 10 років на ринку, в нас працюють тільки професійні програмісти',
        
        
    }
        return render(request, "main/about.html", context)

def contact(request):
        context = {
        'contact': 'Number: 0971112223 Gmail: gmailmain123@gmail.com',
        
        
    }
        return render(request, "main/contact.html", context)