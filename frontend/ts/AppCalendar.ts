import { Calendar } from "@fullcalendar/core";
import { initCalendar } from "./Calendar";

const url = "http://www.intranet.fh.192.168.1.22.nip.io/reserve/calendar/all";

document.addEventListener("DOMContentLoaded", () => {
    let calendar: Calendar;
    const calendarEl = document.getElementById("calendar");
    if (calendarEl) {
        calendar = initCalendar(url, calendarEl);

        document.getElementById("filterRoom")?.addEventListener("change", function () {
            const selectedRoom = (this as HTMLSelectElement).value;
            const selectedUser = (document.getElementById("filterUser") as HTMLSelectElement).value;
            calendar.getEventSources().forEach((source) => { source.remove() });
            calendar.addEventSource({
                url: url,
                extraParams: { room: selectedRoom, user: selectedUser }
            });
            calendar.refetchEvents();
        });
        document.getElementById("filterUser")?.addEventListener("change", function () {
            const selectedUser = (this as HTMLInputElement).value;
            const selectedRoom = (document.getElementById("filterRoom") as HTMLSelectElement).value;
            calendar.getEventSources().forEach((source) => { source.remove() });
            calendar.addEventSource({
                url: url,
                extraParams: { user: selectedUser, room: selectedRoom }
            });
            calendar.refetchEvents();
        });
    }
});