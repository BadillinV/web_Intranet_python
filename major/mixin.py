from django.contrib import messages


class MessageMixin:
    success_message = None
    error_message = None
    info_message = None

    def dispatch(self, request, *args, **kwargs):
        self.request = request
        if self.info_message:
            messages.info(self.request, self.info_message)
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        if self.success_message:
            messages.success(self.request, self.success_message)
        return super().form_valid(form)

    def form_invalid(self, form):
        if self.error_message:
            messages.error(self.request, self.error_message)
        return super().form_invalid(form)
