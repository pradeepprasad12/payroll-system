from django.shortcuts import redirect

class RoleMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        if request.path.startswith('/admin-only/') and request.user.is_authenticated:
            if request.user.role != 'admin':
                return redirect('dashboard')
        return self.get_response(request)
