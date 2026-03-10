from django.http import JsonResponse
import json
from .models import Todo

# Create your views here.
def get_todos(request):
    if request.method == "GET":
        print("ALIVE")
        todos = Todo.objects.all().values()
        return JsonResponse({"message": "Todo list successful", "data": list(todos)})
    else:
        return JsonResponse({"message": "Invalid method"}, status=405)
    
def post_todos(request):
    if request.method == "POST":
        json_data = request.body.decode('utf-8')

        todo = json.loads(json_data)

        Todo.objects.create(
            title=todo["title"],
            description=todo["description"],
            author=todo["author"],
        )
        
        return JsonResponse({"message": "Todo created successfully"}, status=201)
    else:
        return JsonResponse({"message": "Invalid method"}, status=405)
    

def update_todos(request, id):
    if request.method == "PUT":
        json_data = request.body.decode('utf-8')

        todo = json.loads(json_data)
        try:
            get_todo_by_id = Todo.objects.get(id=id)
        except Todo.DoesNotExist:
            return JsonResponse({"message": "Todo not found"},status=404)

        get_todo_by_id.title = todo["title"]
        get_todo_by_id.description = todo["description"]
        get_todo_by_id.author = todo["author"]
        
        get_todo_by_id.save()

        return JsonResponse({"message": "Todo created successfully"}, status=200)
    else:
        return JsonResponse({"message": "Invalid method"}, status=405)
    

def delete_todos(request, id):
    if request.method == "DELETE":  
        try:
            get_book_by_id = Todo.objects.get(id=id)
        except Todo.DoesNotExist:
            return JsonResponse({"message": "Todo not found"},status=404)
        
        get_book_by_id.delete()
    
        return JsonResponse({}, status=204)
    else:
        return JsonResponse({"message": "Invalid method"}, status=405)    