document.addEventListener('alpine:init', () => {
    Alpine.data('captureBlocked', () => ({
        view: true,
        blocked() {
            const e = this.$event;
            if (e.keyCode === 44) {
                this.view = false;
                navigator.clipboard.writeText('Está prohibido la impresión de pantalla')
                    .then(() => {
                        alert('Está prohibido la impresión de pantalla');
                    }
                );
                setTimeout(() => {
                    this.view = true
                }, 3000);
            }
        }
    }));
});