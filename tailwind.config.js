/** @type {import('tailwindcss').Config} */
const url = require("url");
module.exports = {
    content: ['./**/templates/**/*.html'],
    theme: {
        extend: {
            container: {
                center: true,
                padding: '1rem',
            },
            fontFamily: {
                barlow: ['Barlow', 'sans-serif'],
                ibm: ['IBM Plex Sans', 'sans-serif'],
                nunito: ['Nunito Sans', 'sans-serif'],
                dancing: ['Dancing Script', 'cursive']
            },
            backgroundImage: {
                'login-bg': "url('/media/bg-internal/bg-login.jpg')",
                'main-bg': "url('/media/bg-internal/main.jpg')",
                'formulario': "url('/media/bg-internal/formulario.jpg')",
                'resume': "url('/media/bg-internal/resume.jpg')",
                'detail': "url('/media/bg-internal/detail.jpg')",
                'delete': "url('/media/bg-internal/delete.jpg')",
                'default': "url('/media/bg-internal/default.jpg')",
                'files': "url('/media/bg-internal/load-files.jpg')",
                'calendar': "url('/media/bg-internal/calendar.jpg')",
                'media': "url('/media/bg-internal/media.jpg')",
                'stop': "url('/media/bg-internal/stop.jpg')",
                'found': "url('/media/bg-internal/found.jpg')",
                'gazette': "url('/media/bg-internal/gazette.jpg')",
                'filter': "url('/media/bg-internal/filter.jpg')"
            }
        }
    },
    plugins: [],
}
