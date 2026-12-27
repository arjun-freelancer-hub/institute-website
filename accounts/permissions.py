from rest_framework.permissions import BasePermission

class IsAdminRole(BasePermission) :
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            hasattr(request.user, 'role') and
            request.user.role.role == 'admin'  
        )

class IsTeacherRole(BasePermission) :
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            hasattr(request.user, 'role') and
            request.user.role.role == 'teacher'  
        )

class IsStudentRole(BasePermission) :
    def has_permission(self, request, view):
        return (
            request.user.is_authenticated and
            hasattr(request.user, 'role') and
            request.user.role.role == 'student'  
        )