import time
from django.http import HttpResponseForbidden
from django.core.exceptions import PermissionDenied


class CustomStandardMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        start_time = time.time()
        print(f"[LOG] Отримано запит: {request.method} {request.path}")

        user_agent = request.META.get('HTTP_USER_AGENT', '').lower()
        if 'bad-bot' in user_agent and 'admin' in request.path:
            return HttpResponseForbidden("Доступ заборонено: ваш браузер/скрипт заблоковано.")

        request.custom_timestamp = f"Запит оброблено в мікросекундах: {int(start_time * 1000)}"

        response = self.get_response(request)

        duration = time.time() - start_time
        print(f"[LOG] Сформовано відповідь для {request.path}. Час виконання: {duration:.4f} сек.")

        response['X-Execution-Duration-Seconds'] = str(duration)

        return response