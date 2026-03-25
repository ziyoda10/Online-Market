from api.spectacular.urls import urlpatterns as doc_urls
from feedback.urls import urlpatterns as feedback_urls

app_name = 'api'
urlpatterns = []

urlpatterns += doc_urls
urlpatterns += feedback_urls