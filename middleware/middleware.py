from django.core.exceptions import PermissionDenied
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.http import HttpRequest, HttpResponse


class Error403Middleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        response = self.get_response(request)
        return response

    def process_exception(self, request: HttpRequest, exception):
        if isinstance(exception, PermissionDenied):
            return redirect(reverse_lazy('major:403'))

        return None


class Error404Middleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request: HttpRequest):
        response: HttpResponse = self.get_response(request)
        if response.status_code == 404:
            return redirect(reverse_lazy('major:404'))
        return response
