document.addEventListener('alpine:init', () => {
    Alpine.data('view_passwd', () => ({
        view: false,
        ty: 'password',
        init() {
          this.changeType();
        },
        changeType() {
            if (this.view)
                this.ty = "text";
            else
                this.ty = "password";
            this.view = !this.view;
        }
    }));
});