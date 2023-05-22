document.addEventListener("alpine:init", () => {
    Alpine.data('context_menu', () => ({
        visible: false,
        display(normal = false) {
            this.visible = true;
            const parentRect = this.$el.parentElement.getBoundingClientRect();

            if (!normal) {
                this.$refs.ctx.style.top = `${this.$event.clientY - parentRect.top + 50}px`;
                this.$refs.ctx.style.left = `${this.$event.clientX - parentRect.left + 20}px`;
            }

        },
        reset() {
            this.visible = false;
        }
    }));
})