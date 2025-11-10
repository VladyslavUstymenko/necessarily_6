from django.shortcuts import render
from django.http import HttpResponse, HttpResponseRedirect, Http404
from django.urls import reverse
from .models import BloggerData

data = BloggerData()

def home(request):
    return HttpResponse("""
        <h1>Світ блогерів</h1>
        <p>Актуальні новини та найпопулярніші блогери!</p>
        <a href='/profiles/'>Перейти до профілів</a><br>
        <a href='/news/'>Новини</a>
    """)

def profiles(request):
    bloggers = data.get_all()
    table_rows = ""
    for id, info in bloggers.items():
        table_rows += f"""
            <tr>
                <td><a href='/profiles/{id}/'>{info['name']}</a></td>
                <td>{info['category']}</td>
                <td>{info['description']}</td>
            </tr>
        """
    return HttpResponse(f"""
        <h2>Профілі блогерів</h2>
        <table border='1'>
            <tr><th>Ім'я</th><th>Категорія</th><th>Опис</th></tr>
            {table_rows}
        </table>
        <br><a href='/'>На головну</a>
    """)

def profile_detail(request, blogger_id):
    blogger = data.get_by_id(int(blogger_id))
    if not blogger:
        raise Http404("Блогера не знайдено")
    return HttpResponse(f"""
        <h2>{blogger['name']}</h2>
        <p><b>Категорія:</b> {blogger['category']}</p>
        <p><b>Опис:</b> {blogger['description']}</p>
        <p><a href="{blogger['social']}">Соцмережі</a></p>
        <br><a href='/profiles/'>Назад</a>
    """)

def news(request):
    news_list = [
        {'title': 'Блогер Іван запустив новий подкаст', 'date': '2025-11-10'},
        {'title': 'Марія отримала нагороду Lifestyle року', 'date': '2025-11-08'},
    ]

    table_rows = ""
    for n in news_list:
        table_rows += f"<tr><td>{n['title']}</td><td>{n['date']}</td></tr>"

    return HttpResponse(f"""
        <h2>Останні новини</h2>
        <table border='1'>
            <tr><th>Новина</th><th>Дата</th></tr>
            {table_rows}
        </table>
        <br>
        <a href='/'>← Повернутись на головну</a>
    """)