import json
import redis
from django.conf import settings
from django.http import JsonResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import csrf_exempt
from .models import Prompt

# Initialize Redis connection with fallback
try:
    redis_client = redis.from_url(settings.REDIS_URL, decode_responses=True)
    redis_client.ping()
    REDIS_AVAILABLE = True
except Exception:
    REDIS_AVAILABLE = False
    _mock_counts = {}
    print("WARNING: Redis not available. Using in-memory mock counter.")

@method_decorator(csrf_exempt, name='dispatch')
class PromptListView(View):
    def get(self, request):
        tag_name = request.GET.get('tag')
        prompts = Prompt.objects.all()
        
        if tag_name:
            prompts = prompts.filter(tags__name__iexact=tag_name)

        data = [
            {
                "id": str(p.id),
                "title": p.title,
                "complexity": p.complexity,
                "created_at": p.created_at.isoformat(),
                "tags": [t.name for t in p.tags.all()],
            }
            for p in prompts
        ]
        return JsonResponse(data, safe=False)

    def post(self, request):
        try:
            body = json.loads(request.body)
            prompt = Prompt.objects.create(
                title=body.get("title"),
                content=body.get("content"),
                complexity=body.get("complexity"),
            )
            
            # Handle tags
            tags_data = body.get("tags", [])
            from .models import Tag
            for tag_name in tags_data:
                tag, _ = Tag.objects.get_or_create(name=tag_name.lower())
                prompt.tags.add(tag)

            return JsonResponse({
                "id": str(prompt.id),
                "title": prompt.title,
                "content": prompt.content,
                "complexity": prompt.complexity,
                "tags": [t.name for t in prompt.tags.all()],
            }, status=201)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=400)

class PromptDetailView(View):
    def get(self, request, id):
        try:
            prompt = Prompt.objects.get(id=id)
            
            # Redis view counter with fallback
            if REDIS_AVAILABLE:
                redis_key = f"prompt:views:{id}"
                view_count = redis_client.incr(redis_key)
            else:
                _mock_counts[str(id)] = _mock_counts.get(str(id), 0) + 1
                view_count = _mock_counts[str(id)]
            
            return JsonResponse({
                "id": str(prompt.id),
                "title": prompt.title,
                "content": prompt.content,
                "complexity": prompt.complexity,
                "created_at": prompt.created_at.isoformat(),
                "view_count": int(view_count),
                "tags": [t.name for t in prompt.tags.all()],
            })
        except Prompt.DoesNotExist:
            return JsonResponse({"error": "Prompt not found"}, status=404)
        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)
