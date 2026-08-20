from django.shortcuts import render
from django.http import HttpResponseNotFound,Http404,HttpResponseRedirect
from .models import Post,Tag,Category
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator
from .forms import CommentForm
from django.http import HttpResponseRedirect
from django.urls import reverse
from django.db.models import Q

# posts = [
#     {
#         "id": 1,
#         "title": "First Post",
#         "content": "This is the content of the first post.",
#         "author": "Alice"
#     },
#     {
#         "id": 2,
#         "title": "Learning Python",
#         "content": "Python is a versatile and beginner-friendly language.",
#         "author": "Bob"
#     },
#     {
#         "id": 3,
#         "title": "Web Development",
#         "content": "Web development involves frontend and backend technologies.",
#         "author": "Charlie"
#     },
#     {
#         "id": 4,
#         "title": "APIs Explained",
#         "content": "APIs allow different systems to communicate with each other.",
#         "author": "Dana"
#     },
#     {
#         "id": 5,
#         "title": "Final Thoughts",
#         "content": "Consistency is the key to mastering any skill.",
#         "author": "Eve"
#     }
# ]
# posts=[]


# Create your views here.
def home(request):
    all_posts=Post.objects.all().order_by('-id')
    paginator=Paginator(all_posts,4)
    page_number=request.GET.get('p',1)
    page_obj=paginator.get_page(page_number)
    return render(request,'posts/index.html',{"posts" :page_obj,'total':all_posts.count()})

def post(request,id):
    post=get_object_or_404(Post,id=id)
    if request.method=='POST':
        form=CommentForm(request.POST)
        if form.is_valid():
            comment=form.save(commit=False)
            comment.post=post
            comment.user=request.user
            comment.save()
            posturl=reverse('posts',args=[id])
            return HttpResponseRedirect(posturl)

    form = CommentForm()
    return render(request,"posts/post.html",{"post_dict": post,"form":form,"comments": post.comment_set.all()})
    
def Tags(request, id):

    tag = get_object_or_404(Tag, id=id)

    return render(
        request,
        'posts/tags.html',
        {
            'tags': tag.post_set.all(),
            'selected_tag': tag
        }
    )

def category_posts(request, pk):

    category = Category.objects.get(id=pk)

    posts = Post.objects.filter(category=category)

    return render( request,'posts/category_posts.html',{'category': category, 'posts': posts })


def search(request):
    query=request.GET.get('query',None)
    posts=Post.objects.filter(Q(post_title__icontains=query) | Q(post_content__icontains=query)).order_by('-id')
    paginator=Paginator(posts,4)
    page_number=request.GET.get('p',1)
    page_obj=paginator.get_page(page_number)
    return render(request,'posts/search.html',{'posts':page_obj,'query':query,'total':posts.count()})
