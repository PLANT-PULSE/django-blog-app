from django.views.generic import ListView, DetailView, CreateView,UpdateView
from .models import Post

# Views for the blog application


class BlogListView(ListView):
    """Display a list of all blog posts."""
    model = Post
    template_name = 'home.html'


class BlogDetailView(DetailView):
    """Display a single blog post."""
    model = Post
    template_name = 'post_detail.html'


class BlogCreateView(CreateView):
    """Create a new blog post."""
    model = Post
    template_name = 'post_new.html'
    fields = '__all__'
    
class BlogUpdateView(UpdateView):
    """Update an existing blog post."""
    model = Post
    template_name = 'post_edit.html'
    fields = 'title', 'body'   
    
    
