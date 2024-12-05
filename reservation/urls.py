from django.urls import path

from . import views

app_name = 'reservation'

urlpatterns: list[path] = [
    path('room/create', views.RoomCreate.as_view(), name='room-create'),
    path('room/rooms', views.RoomList.as_view(), name='room-index'),
    path('room/<slug:slug>/detail', views.RoomDetail.as_view(), name='room-detail'),
    path('room/<slug:slug>/update', views.RoomUpdate.as_view(), name='room-update'),
    path('room/<slug:slug>/delete', views.RoomDelete.as_view(), name='room-delete'),
    path('calendar/', views.calendar, name='calendar'),
    path('calendar/all', views.caledar_api),
    path('reservation/<int:day>/<int:month>/<int:year>/create', views.ReservationCreate.as_view(),
         name='reservation-create'),
    path('reservation/<int:day>/<int:month>/<int:year>/reservations', views.ReservationList.as_view(),
         name='reservation-index'),
    path('reservation/<slug:slug>/update', views.ReservationUpdate.as_view(), name='reservation-update'),
    path('reservation/<slug:slug>/delete', views.ReservationDelete.as_view(), name='reservation-delete'),
    path('room/filter', views.room_filter, name='room-filter')
]
