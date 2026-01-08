from django.shortcuts import render

def page1_view(request):
    return render(request, 'mainapp/page1.html')

def page2_view(request):
    return render(request, 'mainapp/page2.html')

def page3_view(request):
    return render(request, 'mainapp/page3.html')

def page4_view(request):
    return render(request, 'mainapp/page4.html')

