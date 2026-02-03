from app.views import StuViewSet
from rest_framework.routers import DefaultRouter

router = DefaultRouter()
router.register(r'students', StuViewSet, basename='student')   # models root hai ye name='student' yha pr hum kitne bhi models root bna skte hai
urlpatterns = router.urls
