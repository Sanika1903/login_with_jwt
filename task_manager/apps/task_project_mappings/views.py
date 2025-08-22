from django.shortcuts import render

# Create your views here.
def post(self, request):
            try:
                name = request.data.get("task_types_name")
 
                if not name:
                    return error_response(
                        message="Task type name is required.",
                    )
 
                # Check if a row already exists with same name
                existing_task_type = TaskType.objects.filter(task_types_name=name).first()
 
                if existing_task_type:
                    if existing_task_type.task_types_is_deleted:  
                        # Restore instead of creating a new one
                        existing_task_type.task_types_is_deleted = False
                        existing_task_type.task_types_is_active = True
                        existing_task_type.task_types_updated_at = timezone.now()
                        existing_task_type.save()
 
                        return success_response(
                            message="Task type restored successfully.",
                            data=TaskTypeSerializer(existing_task_type).data,
                        )
 
                    else:
                        # Already exists and active → do not create new, just return success
                        return success_response(
                            message="Task type already exists and is active.",
                            data=TaskTypeSerializer(existing_task_type).data,
                        )
 
                # If no record found → create new
                serializer = TaskTypeSerializer(data=request.data)
                if serializer.is_valid():
                    serializer.save()
                    return created_response(
                        data=serializer.data,
                        message="Task type created successfully."
                    )
 
                return validation_error_response(serializer.errors)
 
            except Exception as e:
                return handle_exception(e, context="create task type")
 
 