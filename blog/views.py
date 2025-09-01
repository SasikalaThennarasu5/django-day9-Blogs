from django.shortcuts import render
from django.core.paginator import Paginator
from django.db.models import Q
from .models import Post, Category

def post_list(request):
    query = request.GET.get('q')
    category_filter = request.GET.get('category')

    posts = Post.objects.all().order_by('-published_date')

    # search
    if query:
        posts = posts.filter(Q(title__icontains=query) | Q(content__icontains=query))

    # filter by category
    if category_filter:
        posts = posts.filter(category__name=category_filter)

    # pagination (5 per page)
    paginator = Paginator(posts, 5)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    categories = Category.objects.all()

    context = {
        'page_obj': page_obj,
        'query': query,
        'category_filter': category_filter,
        'categories': categories
    }
    return render(request, 'blog/post_list.html', context)
