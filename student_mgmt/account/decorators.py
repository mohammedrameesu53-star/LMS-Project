from django.shortcuts import redirect

def admin_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.profile.role == 'ADMIN':
            return view_func(request, *args, **kwargs)
        return redirect('home')
    return wrapper