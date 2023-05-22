document.addEventListener('alpine:init', () => {
    Alpine.data('search', () => ({
        search: '',
        trs: null,
        init() {
            this.trs = this.$el.querySelectorAll('tr');
            this.$watch('search', () => {
                for (const tr of this.trs) {
                    const hijos = tr.children;
                    for (const hijo of hijos) {
                        if (hijo.tagName === 'TH')
                            break;

                        if (hijo.innerText.toLowerCase().indexOf(this.search.toLowerCase()) !== -1) {
                            tr.style.display = 'table-row';
                            break;
                        } else {
                            tr.style.display = 'none';
                        }

                    }
                }
            });
        }
    }));
});