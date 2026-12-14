from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth import login
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib import messages
from django.urls import reverse_lazy
from django.views.generic import CreateView, UpdateView, DeleteView
from .models import Review, Genre, Comment
from .forms import ReviewForm
from reviews.services import fetch_discogs_cover_url

def home(request):
    reviews = Review.objects.select_related('author', 'genre').all()
    genres = Genre.objects.all()
    selected_genre = request.GET.get('genre')

    if selected_genre:
        reviews = reviews.filter(genre__slug=selected_genre)

    context = {
        'reviews': reviews,
        'genres': genres,
        'selected_genre': selected_genre,
    }
    return render(request, 'reviews/index.html', context)


def review_detail(request, pk):
    review = get_object_or_404(Review.objects.select_related('author', 'genre'), pk=pk)
    comments = review.comments.select_related('author').all()

    if request.method == 'POST':
        if not request.user.is_authenticated:
            messages.error(request, 'You must be logged in to post a comment.')
            return redirect('login')

        body = request.POST.get('body', '').strip()
        if body:
            Comment.objects.create(review=review, author=request.user, body=body)
            messages.success(request, 'Your comment has been posted.')
            return redirect('review_detail', pk=review.pk)
        else:
            messages.error(request, 'Comment cannot be empty.')

    context = {
        'review': review,
        'comments': comments,
    }
    return render(request, 'reviews/review_detail.html', context)


class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_form.html'

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, 'Your album review has been published!')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('review_detail', kwargs={'pk': self.object.pk})


class ReviewUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Review
    form_class = ReviewForm
    template_name = 'reviews/review_form.html'

    def test_func(self):
        return self.get_object().author == self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Your review has been updated!')
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy('review_detail', kwargs={'pk': self.object.pk})


class ReviewDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Review
    template_name = 'reviews/review_confirm_delete.html'
    success_url = reverse_lazy('home')

    def test_func(self):
        return self.get_object().author == self.request.user

    def form_valid(self, form):
        messages.success(self.request, 'Your review has been deleted.')
        return super().form_valid(form)


@login_required
def comment_delete(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    review_pk = comment.review.pk

    if comment.author != request.user:
        messages.error(request, 'You can only delete your own comments.')
        return redirect('review_detail', pk=review_pk)

    if request.method == 'POST':
        comment.delete()
        messages.success(request, 'Comment deleted.')

    return redirect('review_detail', pk=review_pk)


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome, {user.username}! Your account has been created.')
            return redirect('home')
    else:
        form = UserCreationForm()

    return render(request, 'registration/signup.html', {'form': form})
