import WebViewer from "@pdftron/webviewer";

document.addEventListener('alpine:init', () => {
    Alpine.data('documents', () => ({
        init_view(url, secure) {
            WebViewer({
                    path: '/static/webviewer/public',
                    initialDoc: url,
                },
                document.getElementById('viewer'))
                .then(instance => {
                    instance.UI.setLanguage('es');
                    instance.UI.disableElements(['toolbarGroup-Annotate', 'toolbarGroup-Shapes', 'toolbarGroup-Insert', 'toolbarGroup-Forms', 'toolbarGroup-FillAndSign','toolbarGroup-Edit']);
                    instance.UI.disableElements(['copyTextButton', 'toggleNotesButton', 'textPopup', 'selectToolButton', 'fullScreenButton', 'settingsButton']);
                    if (secure === 'True') {
                        instance.UI.disableElements(['menuButton']);
                    }
                });
        }
    }));
});