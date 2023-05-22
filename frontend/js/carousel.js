document.addEventListener('alpine:init', () => {
    Alpine.data('carousel', param => {
        return {
            imgWidth: 0,
            currentPosition: 0,
            auto: null,
            init() {
                this.imgWidth = this.$refs[`carouselContainer_${param}`].clientWidth;
                this.startCarousel();
            },
            startCarousel() {
                this.auto = setInterval(() => this.next(), 5000);
            },
            prev() {
                this.currentPosition += this.imgWidth;
                if (this.currentPosition > 0) {
                    this.currentPosition = -this.imgWidth * (this.$refs[`carouselContainer_${param}`].children.length - 1);
                }

                this.$refs[`carouselContainer_${param}`].style.transform = `translateX(${this.currentPosition}px)`;
            },
            next() {
                this.currentPosition -= this.imgWidth;
                if (this.currentPosition < -this.imgWidth * (this.$refs[`carouselContainer_${param}`].children.length - 1)) {
                    this.currentPosition = 0;
                }
                this.$refs[`carouselContainer_${param}`].style.transform = `translateX(${this.currentPosition}px)`;
            },
            stop() {
                clearInterval(this.auto);
            },
            resume() {
                setTimeout(() => this.startCarousel(), 1000);
            }
        }
    });
});