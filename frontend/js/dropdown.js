document.addEventListener('alpine:init', () => {
    Alpine.data('dropdown', function () {
        return {
            view: this.$persist(false).as(_.uniqueId('dropdown')),
            change() {
                this.view = !this.view;
            }
        }
    });
});