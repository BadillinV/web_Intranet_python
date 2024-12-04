from django import forms

from .models import Room, Reservation


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = ['name', 'location', 'color']
        widgets = {
            'color': forms.widgets.Input(attrs={'type': 'color'})
        }


class ReservationForm(forms.ModelForm):
    class Meta:
        model = Reservation
        fields = ['date_init', 'date_end', 'room', 'reason']
        widgets = {
            'date_init': forms.widgets.DateTimeInput(attrs={'type': 'datetime-local'}),
            'date_end': forms.widgets.DateTimeInput(attrs={'type': 'datetime-local'})
        }

    def clean(self):
        cleaned_data = super().clean()
        date_init = cleaned_data.get('date_init')
        date_end = cleaned_data.get('date_end')
        room = cleaned_data.get('room')

        existing_reservation = Reservation.objects.filter(
            room=room, date_init__lt=date_end, date_end__gt=date_init).exclude(id=self.instance.id)

        if existing_reservation.exists():
            raise forms.ValidationError(
                'La sala seleccionada ya se encuentra reservada para ese horario, por favor verifique disponibilidad')

        return cleaned_data
