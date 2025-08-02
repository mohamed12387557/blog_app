from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.urls import reverse
from django.contrib.auth import login
from .models import Post, Comment, Like, Notification
from .forms import PostForm, CommentForm, RegisterForm




def post_list(request):
    posts = Post.objects.all().order_by('-published_date')
    return render(request, 'blog_app/post_list.html', {'posts': posts})


def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk)
    comments = Comment.objects.filter(post=post)
    is_liked = Like.objects.filter(post=post, user=request.user).exists() if request.user.is_authenticated else False
    return render(request, 'blog_app/post_detail.html', {
        'post': post,
        'comments': comments,
        'is_liked': is_liked
    })


@login_required
def post_create(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = PostForm()
    return render(request, 'blog_app/post_form.html', {'form': form})


@login_required
def post_edit(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author != request.user:
        return redirect('post_detail', pk=pk)

    form = PostForm(request.POST or None, instance=post)
    if form.is_valid():
        form.save()
        return redirect('post_detail', pk=pk)
    return render(request, 'blog_app/post_form.html', {'form': form})


@login_required
def post_delete(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if post.author == request.user:
        post.delete()
    return redirect('post_list')


@login_required
def add_comment(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
            Notification.objects.create(
                user=post.author,
                message=f"{request.user.username} commented on your post",
                url=reverse('post_detail', args=[pk])
            )
            return redirect('post_detail', pk=pk)
    else:
        form = CommentForm()
    return render(request, 'blog_app/comment_form.html', {'form': form})



@login_required
def edit_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    if comment.user != request.user:
        return redirect('post_detail', pk=comment.post.pk)

    form = CommentForm(request.POST or None, instance=comment)
    if form.is_valid():
        form.save()
        return redirect('post_detail', pk=comment.post.pk)
    return render(request, 'blog_app/comment_form.html', {'form': form})


@login_required
def delete_comment(request, comment_id):
    comment = get_object_or_404(Comment, id=comment_id)
    if comment.user == request.user:
        post_pk = comment.post.pk
        comment.delete()
        return redirect('post_detail', pk=post_pk)
    return redirect('post_detail', pk=comment.post.pk)



@login_required
def toggle_like(request, pk):
    post = get_object_or_404(Post, pk=pk)
    like, created = Like.objects.get_or_create(post=post, user=request.user)

    if not created:
        like.delete()
    else:
        Notification.objects.create(
            user=post.author,
            message=f"{request.user.username} liked your post",
            url=reverse('post_detail', args=[pk])
        )
    return redirect('post_detail', pk=pk)



@login_required
def notifications(request):
    notifications = Notification.objects.filter(user=request.user).order_by('-id')
    return render(request, 'blog_app/notifications.html', {'notifications': notifications})



@login_required
def mark_as_read(request, notification_id):
    notification = get_object_or_404(Notification, id=notification_id, user=request.user)
    notification.read = True
    notification.save()
    return redirect('notifications')



def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('post_list')
    else:
        form = RegisterForm()
    return render(request, 'blog_app/register.html', {'form': form})
