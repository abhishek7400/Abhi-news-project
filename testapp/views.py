from django.shortcuts import render

# Create your views here.
def news_info(request):
    return render(request, 'testapp/index.html')


def movies_view(request):
    head_msg = 'Movies Information'
    sub_msg1 = 'Maalik movie was block buster'
    sub_msg2 = '120 Bahadur is based on Indian Army'
    sub_msg3 = 'Planning for KGF3 waiting for upcoming Movies'
    type = 'movies'
    my_dict = {'head_msg': head_msg, 'sub_msg1': sub_msg1, 'sub_msg2': sub_msg2,'sub_msg3': sub_msg3, 'type': type}
    return render(request, 'testapp/news.html',my_dict)

def sports_view(request):
    head_msg = 'Sports Information'
    sub_msg1 = 'Cricket is most viewing games in india'
    sub_msg2 = 'Ronaldo is best player of Football'
    sub_msg3 = 'Hockey is national game of india'
    type = 'sports'
    my_dict = {'head_msg': head_msg, 'sub_msg1': sub_msg1, 'sub_msg2': sub_msg2,'sub_msg3': sub_msg3, 'type': type}
    return render(request, 'testapp/news.html',my_dict)

def news_view(request):
    head_msg = 'News Information'
    sub_msg1 = 'US Military Launches Airstrikes in Syria'
    sub_msg2 = 'Tropical Cyclone Koji Leaves Thousands Without Power in Australia'
    sub_msg3 = 'FIFA World Cup 2026 Trophy Arrives in India'
    type = 'news'
    my_dict = {'head_msg': head_msg, 'sub_msg1': sub_msg1, 'sub_msg2': sub_msg2,'sub_msg3': sub_msg3, 'type': type}
    return render(request, 'testapp/news.html',my_dict)