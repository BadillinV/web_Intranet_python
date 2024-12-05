import { initCalendar } from "./Calendar";

document.addEventListener("DOMContentLoaded", () => {
    const calendarEl = document.getElementById("calendar");
    if (calendarEl) {
        initCalendar("http://127.0.0.1:8000/reserve/calendar/all", calendarEl);
    }
})