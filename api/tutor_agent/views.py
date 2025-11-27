from django.views import View
from .tasks import inference_ai
from django.http import JsonResponse, HttpResponse

from django.shortcuts import render

class WebSocketTest(View):
    def get(self, request, *args, **kwargs):
      try:
          return render(request, "websocket.html")
      except Exception as e:
          print(str(e))
          return HttpResponse({'error': str(e)}, status=500)

class InferenceAI(View):
    def get(self, request, *args, **kwargs):
        try:
            task = inference_ai.delay()  # start the celery worker
            return JsonResponse({'data': 'initialising', 'task_id': task.id}, status=200)     
        except Exception as e:
            return JsonResponse({'error': str(e)}, status=500)    