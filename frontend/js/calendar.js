document.addEventListener('alpine:init', () => {
    Alpine.data('calendar', () => ({
        calendarBody: null,
        currentDate: null,
        init() {
            this.calendarBody = this.$refs.calendarBody;

            // Se asigna una fecha actual para el calendario
            this.currentDate = new Date();

            // Se genera el calendario inicial
            this.generateCalendar();
        },
        setUrl(url) {
            this.url = url;
        },
        //Generador de los días del mes en la tabla
        generateCalendar() {
            // De limpia el cuerpo de la tabla
            this.calendarBody.innerHTML = '';

            // Obtenemos el año y el mes actual
            const currentYear = this.currentDate.getFullYear();
            const currentMonth = this.currentDate.getMonth();
            this.$refs.link.href = `/reserve/reservation/0/${currentMonth}/${currentYear}/reservations`
            this.$refs.today.href = `/reserve/reservation/1/${currentMonth}/${currentYear}/reservations`

            // Se obtiene el primer día del mes
            const firstDayOfMonth = new Date(currentYear, currentMonth, 1).getDay();

            // Se obtiene el número de días del mes actual
            const daysInMonth = new Date(currentYear, currentMonth + 1, 0).getDate();

            // Se crea un contador para generar los días del mes
            let dayCount = 1;

            // Se crea una fila para cada semana del mes
            for (let i = 0; i < 6; i++) {
                const row = document.createElement('tr');

                // Se crea una columna para cada día del mes
                for (let j = 0; j < 7; j++) {
                    const cell = document.createElement('td');
                    cell.classList.add('td-calendar');
                    const  a = document.createElement('a');
                    a.classList.add('a-calendar');

                    // Si estamos en la primera semana del mes y el día actual no es domingo,
                    // añadimos celdas vacías hasta llegar al primer día del mes
                    if (i === 0 && j < firstDayOfMonth) {
                        cell.textContent = '';
                    } else if (dayCount > daysInMonth) {
                        // Si ya se han generado todos los días del mes
                        // se deja la celda vacía
                        continue;
                    } else {
                        a.classList.add('calendar-select');
                        // Si se encuentra en el mes actual, se genera el día correspondiente.
                        const date = new Date(currentYear, currentMonth, dayCount);
                        cell.appendChild(a)
                        a.textContent = dayCount;
                        a.href = `/reserve/reservation/${dayCount}/${currentMonth}/${currentYear}/create`;

                        // Si el día actual es hoy, se añade una clase especial para darle estilo.
                        if (date.toDateString() === new Date().toDateString()) {
                            a.classList.add('today');
                        }

                        // Se incrementa el contador de días
                        dayCount++;
                    }

                    // Se añade la celda a la fila
                    row.appendChild(cell);
                }

                // Se añade la fila al cuerpo
                this.calendarBody.appendChild(row);
            }

            // Se actualiza el título del mes
            const currentMonthName = this.currentDate.toLocaleDateString('es-MX', {month: 'long'});
            const currentYearNumber = this.currentDate.getFullYear();
            this.$refs.currentMonth.textContent = `${currentMonthName} ${currentYearNumber}`;
        },
        // Se crea la función para el botón del mes anterior
        previousMonth() {
            // Se resta un mes a la fecha actual
            this.currentDate.setMonth(this.currentDate.getMonth() - 1);

            // Se genera el calendario actualizado
            this.generateCalendar();
        },
        // Se crea la función para el botón mes siguiente
        nextMonth() {
            // Añadimos un mes a la fecha actual
            this.currentDate.setMonth(this.currentDate.getMonth() + 1);

            // Se genera el calendario actualizado
            this.generateCalendar();
        }
    }));
});
