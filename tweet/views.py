from django.shortcuts import render, redirect, get_object_or_404
from django.http import Http404
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import Tweet
from .forms import TweetForm, RegisterForm


def index(request):
    tweets = Tweet.objects.select_related('user').order_by('-created_at')
    return render(request, 'tweet/index.html', {'tweets': tweets})


def detail(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id)
    return render(request, 'tweet/detail.html', {'tweet': tweet})


@login_required
def create_tweet(request):
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES)
        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            messages.success(request, 'Tweet created')
            return redirect('tweet:index')
    else:
        form = TweetForm()
    return render(request, 'tweet/tweet_form.html', {'form': form, 'action': 'Create'})


@login_required
def edit_tweet(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id)
    if tweet.user != request.user:
        raise Http404('No tweet matches the given query')
    if request.method == 'POST':
        form = TweetForm(request.POST, request.FILES, instance=tweet)
        if form.is_valid():
            form.save()
            messages.success(request, 'Tweet updated')
            return redirect('tweet:detail', tweet_id=tweet.id)
    else:
        form = TweetForm(instance=tweet)
    return render(request, 'tweet/tweet_form.html', {'form': form, 'action': 'Edit'})


@login_required
def delete_tweet(request, tweet_id):
    tweet = get_object_or_404(Tweet, id=tweet_id)
    if tweet.user != request.user:
        raise Http404('No tweet matches the given query')
    if request.method == 'POST':
        tweet.delete()
        messages.success(request, 'Tweet deleted')
        return redirect('tweet:index')
    return render(request, 'tweet/tweet_confirm_delete.html', {'tweet': tweet})


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, 'Registration successful. You can now log in.')
            return redirect('tweet:login')
    else:
        form = RegisterForm()
    return render(request, 'tweet/register.html', {'form': form})
