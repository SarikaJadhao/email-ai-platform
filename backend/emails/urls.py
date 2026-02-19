from django.urls import path
from .views import (
    dashboard_view,
    compose_view,
    email_detail_view,
    delete_email_view,
    processing_view,
    email_status,
    CreateEmailAPIView
)

urlpatterns = [
    path("create/", CreateEmailAPIView.as_view(), name="create-email"),
    path("", dashboard_view, name="dashboard"),
    path("compose/", compose_view, name="compose"),
    path("email/<int:email_id>/", email_detail_view, name="email_detail"),
    path("delete/<int:email_id>/", delete_email_view, name="delete_email"),
    path("processing/<int:email_id>/", processing_view, name="processing"),
    path("status/<int:email_id>/", email_status, name="email_status"),

]


