from django.shortcuts import render, get_object_or_404, redirect
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q, Count
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.views.decorators.http import require_POST
from .models import Post, Category, Comment, Tag
from .forms import CommentForm, PostSearchForm, UserRegistrationForm, ContactForm


def post_list(request):
    """Display a list of published blog posts with search and filtering."""
    posts = Post.objects.filter(status='published').select_related('author', 'category')
    
    # Search functionality
    search_form = PostSearchForm(request.GET)
    if search_form.is_valid():
        search_query = search_form.cleaned_data.get('search')
        category = search_form.cleaned_data.get('category')
        
        if search_query:
            posts = posts.filter(
                Q(title__icontains=search_query) |
                Q(content__icontains=search_query) |
                Q(excerpt__icontains=search_query)
            )
        
        if category:
            posts = posts.filter(category=category)
    
    # Get popular posts (most viewed)
    popular_posts = Post.objects.filter(status='published').order_by('-views_count')[:5]
    
    # Get categories with post counts
    categories = Category.objects.annotate(post_count=Count('posts')).order_by('name')
    
    # Get recent posts
    recent_posts = Post.objects.filter(status='published').order_by('-published_at')[:5]
    
    # Get tags
    tags = Tag.objects.annotate(post_count=Count('tag_posts')).order_by('-post_count')[:10]
    
    # Pagination
    paginator = Paginator(posts, 6)  # 6 posts per page
    page = request.GET.get('page')
    
    try:
        posts = paginator.page(page)
    except PageNotAnInteger:
        posts = paginator.page(1)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)
    
    context = {
        'posts': posts,
        'search_form': search_form,
        'popular_posts': popular_posts,
        'categories': categories,
        'recent_posts': recent_posts,
        'tags': tags,
    }
    return render(request, 'blog/post_list.html', context)


def post_detail(request, slug):
    """Display a single blog post with comments."""
    post = get_object_or_404(Post, slug=slug, status='published')
    
    # Increment view count
    post.increment_views()
    
    # Get approved comments
    comments = post.comments.filter(approved=True).select_related('author')
    
    # Get related posts (same category, excluding current post)
    related_posts = Post.objects.filter(
        category=post.category,
        status='published'
    ).exclude(id=post.id)[:3]
    
    # Handle comment form
    if request.method == 'POST':
        comment_form = CommentForm(request.POST)
        if comment_form.is_valid():
            comment = comment_form.save(commit=False)
            comment.post = post
            comment.author = request.user
            comment.save()
            messages.success(request, 'Your comment has been submitted and is awaiting approval.')
            return redirect('blog:post_detail', slug=post.slug)
    else:
        comment_form = CommentForm()
    
    context = {
        'post': post,
        'comments': comments,
        'comment_form': comment_form,
        'related_posts': related_posts,
    }
    return render(request, 'blog/post_detail.html', context)


def category_posts(request, category_slug):
    """Display posts filtered by category."""
    category = get_object_or_404(Category, slug=category_slug)
    posts = Post.objects.filter(category=category, status='published').select_related('author')
    
    # Pagination
    paginator = Paginator(posts, 6)
    page = request.GET.get('page')
    
    try:
        posts = paginator.page(page)
    except PageNotAnInteger:
        posts = paginator.page(1)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)
    
    context = {
        'category': category,
        'posts': posts,
    }
    return render(request, 'blog/category_posts.html', context)


def tag_posts(request, tag_slug):
    """Display posts filtered by tag."""
    tag = get_object_or_404(Tag, slug=tag_slug)
    posts = Post.objects.filter(
        post_tags__tag=tag,
        status='published'
    ).select_related('author', 'category')
    
    # Pagination
    paginator = Paginator(posts, 6)
    page = request.GET.get('page')
    
    try:
        posts = paginator.page(page)
    except PageNotAnInteger:
        posts = paginator.page(1)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)
    
    context = {
        'tag': tag,
        'posts': posts,
    }
    return render(request, 'blog/tag_posts.html', context)


def about(request):
    """About page."""
    return render(request, 'blog/about.html')


def contact(request):
    """Contact page with form."""
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            # In a real application, you would send an email here
            messages.success(request, 'Thank you for your message! We will get back to you soon.')
            return redirect('blog:contact')
    else:
        form = ContactForm()
    
    context = {
        'form': form,
    }
    return render(request, 'blog/contact.html', context)


def register(request):
    """User registration page."""
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! You can now log in.')
            return redirect('admin:login')
    else:
        form = UserRegistrationForm()
    
    context = {
        'form': form,
    }
    return render(request, 'blog/register.html', context)


@login_required
@require_POST
def like_post(request, post_id):
    """Like/unlike a post (AJAX endpoint)."""
    post = get_object_or_404(Post, id=post_id)
    # This is a simple implementation - you might want to create a Like model
    # for more sophisticated like functionality
    return JsonResponse({'status': 'success', 'likes': 0})


def search_posts(request):
    """Advanced search page."""
    query = request.GET.get('q', '')
    posts = Post.objects.filter(status='published')
    
    if query:
        posts = posts.filter(
            Q(title__icontains=query) |
            Q(content__icontains=query) |
            Q(excerpt__icontains=query) |
            Q(author__username__icontains=query) |
            Q(category__name__icontains=query)
        )
    
    # Pagination
    paginator = Paginator(posts, 10)
    page = request.GET.get('page')
    
    try:
        posts = paginator.page(page)
    except PageNotAnInteger:
        posts = paginator.page(1)
    except EmptyPage:
        posts = paginator.page(paginator.num_pages)
    
    context = {
        'posts': posts,
        'query': query,
    }
    return render(request, 'blog/search_results.html', context)

