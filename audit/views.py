from django.contrib.auth.decorators import user_passes_test
from django.shortcuts import render
from django.http import HttpRequest
from auditlog.models import LogEntry


@user_passes_test(lambda user: user.is_superuser)
def history(request: HttpRequest):
    log_entries = LogEntry.objects.all()
    return render(request, 'audit/index.html', {'logEntries': log_entries})
