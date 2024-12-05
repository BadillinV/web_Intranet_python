from datetime import datetime
from django.urls import reverse_lazy
from django.shortcuts import render
from django.http import HttpRequest, JsonResponse
from django.views.generic import CreateView, ListView, DetailView, UpdateView, DeleteView
from django.contrib.auth.mixins import PermissionRequiredMixin
from django.contrib.auth.decorators import permission_required

from .models import Room, Reservation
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
    return render(request, 'reservation/test.html')


def caledar_api(request: HttpRequest):
    reservations = Reservation.objects.all()
    reservation_list = [{'id': reserve.id, 'start': reserve.date_init, 'end': reserve.date_end,
                         'description': reserve.reason, 'user': reserve.user.first_name ,'title': f'{reserve.room.name} - Reservada', 'color': reserve.room.color} for reserve in reservations]
    return JsonResponse(reservation_list, safe=False)


class ReservationCreate(MessageMixin, PermissionRequiredMixin, CreateView):
    permission_required = 'reservation.add_reservation'
    model = Reservation
    form_class = ReservationForm
    template_name = 'reservation/create.html'
    success_url = reverse_lazy('reservation:calendar')
    success_message = '¡Se Reservo Correctamente!'
    error_message = '¡Error al reservar!, INTENTE NUEVAMENTE'

    def get_initial(self):
        year = self.kwargs.get('year')
        month = self.kwargs.get('month')
        day = self.kwargs.get('day')

        date = datetime(year, month + 1, day,
                        datetime.now().hour, datetime.now().minute)

        return {'date_init': date.strftime('%Y-%m-%dT%H:%M'), 'date_end': date.strftime('%Y-%m-%dT%H:%M')}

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
