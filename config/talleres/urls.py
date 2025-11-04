from rest_framework.routers import DefaultRouter
from .views import TipoTallerViewSet, TallerViewSet

router = DefaultRouter()
router.register(r'tipos-taller', TipoTallerViewSet, basename='tipo-taller')
router.register(r'talleres', TallerViewSet, basename='taller')

urlpatterns = router.urls
