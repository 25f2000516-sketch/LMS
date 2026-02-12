from rest_framework.routers import DefaultRouter
from .views import BookViewSet, StudentViewSet, IssueBookViewSet

router = DefaultRouter()
router.register(r'books', BookViewSet)
router.register(r'students', StudentViewSet)
router.register(r'issues', IssueBookViewSet)

urlpatterns = router.urls
