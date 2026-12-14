import logging
from time import perf_counter
from uuid import uuid4

logger = logging.getLogger('project.requests')


class RequestLoggingMiddleware:

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        request.request_id = uuid4().hex
        started = perf_counter()
        response = self.get_response(request)
        elapsed_ms = (perf_counter() - started) * 1000
        response['X-Request-ID'] = request.request_id
        level = logging.ERROR if response.status_code >= 500 else (
            logging.WARNING if response.status_code >= 400 else logging.INFO
        )
        # Never log POST data, passwords, cookies or query strings.
        logger.log(
            level,
            'request_id=%s method=%s path=%s status=%s user_id=%s duration_ms=%.2f',
            request.request_id, request.method, request.path, response.status_code,
            request.user.pk if request.user.is_authenticated else '-', elapsed_ms,
        )
        return response
