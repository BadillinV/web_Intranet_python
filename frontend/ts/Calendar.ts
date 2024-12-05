import { Calendar } from "@fullcalendar/core";
import dayGridPlugin from "@fullcalendar/daygrid";
import timeGridPlugin from "@fullcalendar/timegrid";
import interactionPlugin from "@fullcalendar/interaction";
import listPlugin from "@fullcalendar/list";
import esLocale from "@fullcalendar/core/locales/es-us";
import tippy from "tippy.js";
import "tippy.js/dist/tippy.css";
import "tippy.js/themes/translucent.css";

export function initCalendar(apiUrl: string, calendarEl: HTMLElement) {
    const calendar = new Calendar(calendarEl, {
        themeSystem: "bootstrap5",
        plugins: [dayGridPlugin, timeGridPlugin, listPlugin, interactionPlugin],
        initialView: "dayGridMonth",
        selectable: true,
        locale: esLocale,
        contentHeight: "auto",
        headerToolbar: {
            left: 'prev,next today',
            center: 'title',
            right: 'dayGridMonth,timeGridDay,timeGridWeek,listWeek', // Configura las vistas disponibles
        },
        events: async (fetchInfo, successCallback, failureCallback) => {
            try {
                const response = await fetch(apiUrl);
                if (!response.ok) throw new Error('Fallo al cargar los eventos');
                const events: [Event] = await response.json();
                successCallback(events);
            } catch (error: any) {
                console.error('Error fetching events:', error);
                failureCallback(error);
            }
        },
        eventMouseEnter: function (info) {
            tippy(info.el, {
                content: /*html*/ `
            <div class="event-tooltip">
                <h6 class="event-tooltip-title">${info.event.title}</h6>
                <div class="event-tooltip-content">
                    <p><strong>Inicio:</strong> ${info.event.start?.toLocaleString()}</p>
                    <p><strong>Fin:</strong> ${info.event.end?.toLocaleString()}</p>
                    <p><strong>Reservó:</strong> ${info.event.extendedProps.user}</p>
                    <p><strong>Motivo:</strong> ${info.event.extendedProps.description || "No especificado"}</p>
                </div>
            </div>
        `,
                theme: "translucent",
                allowHTML: true,
                interactive: true,
                placement: "top",
                animation: "shift-away",
                delay: [200, 100], // Retrasos al mostrar y ocultar
                duration: [300, 200], // Animación al mostrar y ocultar
                maxWidth: "300px", // Limitar ancho

            });
        },
    });
    calendar.render();
}