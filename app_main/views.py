from django.shortcuts import render

from app_main.models import Post, Contact



def post_page(request):
    posts = Post.objects.all()

    return render(
        request=request,
        template_name="home_page.html",
        context={"posts": posts}
    )

def contact_page(request):
    contacts = Contact.objects.all()

    return render(
        request=request,
        template_name="contact_page.html",
        context={"contacts": contacts}
    )
