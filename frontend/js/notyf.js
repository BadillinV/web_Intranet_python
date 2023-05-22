import {Notyf} from "notyf";

const notyf = new Notyf();

window.notify = function (message, type = '') {
    switch (type.trim()) {
        case 'success':
            notyf.success(message);
            break;
        case 'error':
            notyf.error(message);
            break;
        default:
            notyf.dismiss(message);
    }
}
