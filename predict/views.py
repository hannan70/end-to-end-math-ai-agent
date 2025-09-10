
from django.shortcuts import render
from .helper import create_assistant_agent
import json
from django.http import JsonResponse


def home(request):
    return render(request, "./pages/index.html")

# Create your views here.
def predict(request):
    if request.method == "POST":
        data = json.loads(request.body)
        user_question = data.get("message")
 
        # call machine learning model
        response = create_assistant_agent(user_question)

        print(response)
        return JsonResponse({"response": response["output"]})

    return JsonResponse({'error': 'Invalid request'}, status=400)