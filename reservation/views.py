from datetime import datetime
from django.urls import reverse_lazy
from django.shortcuts import render
from django.http import HttpRequest, JsonResponse
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.decorators import permission_required
from django.db.models import Q

from .models import Room, Reservation
from company.models import User
from .forms import RoomForm, ReservationForm
from .filters import RoomFilter
from major.mixin import MessageMixin


class RoomCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'reservation.add_room'
    model = Room
    form_class = RoomForm
    template_name = 'room/create.html'
    success_url = reverse_lazy('reservation:room-index')
    success_message = '¡Se Agrego La Sala Correctamente!'
    error_message = '¡Error al agregar sala!, INTENTE NUEVAMENTE'


class RoomList(PermissionRequiredMixin, ListView):
    permission_required = 'reservation.view_room'
    model = Room
    context_object_name = 'rooms'
    template_name = 'room/index.html'
    ordering = 'name'
    paginate_by = 5


class RoomDetail(PermissionRequiredMixin, DetailView):
    permission_required = 'reservation.view_room'
    model = Room
    context_object_name = 'room'
    template_name = 'room/detail.html'
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'


class RoomUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'reservation.change_room'
    model = Room
    form_class = RoomForm
    context_object_name = 'room'
    template_name = 'room/update.html'
    success_url = reverse_lazy('reservation:room-index')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'


class RoomDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'reservation.delete_room'
    model = Room
    context_object_name = 'room'
    template_name = 'room/delete.html'
    success_url = reverse_lazy('reservation:room-index')
    success_message = 'Eliminación Correcta!'
    error_message = '¡Error al eliminar!, INTENTE NUEVAMENTE'


def calendar(request: HttpRequest) -> render:
    rooms = Room.objects.all()
    users = User.objects.filter(Q(is_superuser=True) | Q(
        groups__name='Reservar Sala')).distinct()
    return render(request, 'reservation/calendar.html', {'rooms': rooms, 'users': users})


def caledar_api(request: HttpRequest):
    current_year = datetime.now().year
    user = request.user
    roomFilter = request.GET.get('room')
    userFilter = request.GET.get('user')
    if roomFilter and roomFilter != '0' and userFilter and userFilter != '0':
        reservations = Reservation.objects.filter(
            room__id=roomFilter, user__slug=userFilter, date_init__year__gte=current_year)
    elif roomFilter and roomFilter != '0':
        reservations = Reservation.objects.filter(room__id=roomFilter, date_init__year__gte=current_year)
    elif userFilter and userFilter != '0':
        reservations = Reservation.objects.filter(user__slug=userFilter,  date_init__year__gte=current_year)
    else:
        reservations = Reservation.objects.filter( date_init__year__gte=current_year).all()
    reservation_list = [{'id': reserve.id, 'slugReservation': reserve.slug, 'start': reserve.date_init, 'end': reserve.date_end,
                         'description': reserve.reason, 'user': reserve.user.first_name, 'title': f'{reserve.room.name} - Reservada', 'color': reserve.room.color, 'is_change': True if user.id == reserve.user.id or user.is_superuser else False} for reserve in reservations]
    return JsonResponse(reservation_list, safe=False)


class ReservationCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'reservation.add_reservation'
    model = Reservation
    form_class = ReservationForm
    template_name = 'reservation/create.html'
    success_url = reverse_lazy('reservation:calendar')
    success_message = '¡Se Reservo Correctamente!'
    error_message = '¡Error al reservar!, INTENTE NUEVAMENTE'

    def form_valid(self, form):
        date_init = form.cleaned_data.get('date_init')
        date_end = form.cleaned_data.get('date_end')

        if date_init >= date_end:
            form.add_error(
                'date_init', 'La fecha de inicio debe ser anterior a la fecha de finalización.')
            return super().form_invalid(form)

        form.instance.user = self.request.user
        return super().form_valid(form)


class ReservationList(PermissionRequiredMixin, ListView):
    permission_required = 'reservation.view_reservation'
    model = Reservation
    context_object_name = 'reservations'
    ordering = 'date_init'
    paginate_by = 10
    template_name = 'reservation/index.html'

    def get_queryset(self):
        day = int(self.kwargs['day'])
        month = int(self.kwargs['month']) + 1
        year = int(self.kwargs['year'])

        if day == 0:
            queryset = Reservation.objects.filter(date_init__month=month, date_init__year=year) \
                .order_by('room__name', 'date_init')
        else:
            queryset = Reservation.objects.filter(
                date_init__date=datetime.today()).order_by('room__name', 'date_init')

        return queryset


class ReservationUpdate(MessageMixin, PermissionRequiredMixin, UpdateView):
    permission_required = 'reservation.change_reservation'
    model = Reservation
    form_class = ReservationForm
    context_object_name = 'reservation'
    template_name = 'reservation/update.html'
    success_url = reverse_lazy('reservation:calendar')
    success_message = '¡Modificación Correcta!'
    error_message = '¡Error al modificar!, INTENTE NUEVAMENTE'

    def get_initial(self):
        instance: Reservation = self.get_object()

        return {'date_init': instance.date_init.astimezone().strftime('%Y-%m-%dT%H:%M'),
                'date_end': instance.date_end.astimezone().strftime('%Y-%m-%dT%H:%M')}

    def form_valid(self, form):
        date_init = form.cleaned_data.get('date_init')
        date_end = form.cleaned_data.get('date_end')

        if date_init >= date_end:
            form.add_error(
                'date_init', 'La fecha de inicio debe ser anterior a la fecha de finalización.')
            return super().form_invalid(form)

        form.instance.user = self.get_object().user
        return super().form_valid(form)


class ReservationDelete(MessageMixin, PermissionRequiredMixin, DeleteView):
    permission_required = 'reservation.delete_reservation'
    model = Reservation
    context_object_name = 'reservation'
    template_name = 'reservation/delete.html'
    success_url = reverse_lazy('reservation:calendar')
    success_message = '¡Eliminación Correcta!'
    error_message = '¡Error al elimar!, INTENTE NUEVAMENTE'


@permission_required('reservation.change_room')
def room_filter(request: HttpRequest) -> render:
    filtro = RoomFilter(request.GET, Room.objects.all())
    return render(request, 'room/filter.html', {'filtro': filtro})
