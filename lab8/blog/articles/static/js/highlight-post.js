$(document).ready(function () {

    $('.one-post').hover(
        function (event) {
            $(event.currentTarget)
                .find('.one-post-shadow')
                .stop()
                .animate({opacity: '0.1'}, 300);
        },
        function (event) {
            $(event.currentTarget)
                .find('.one-post-shadow')
                .stop()
                .animate({opacity: '0'}, 300);
        }
    );

    $('.logo-image').hover(
        function () {
            $(this).stop().animate({width: '+=20px'}, 300);
        },
        function () {
            $(this).stop().animate({width: '-=20px'}, 300);
        }
    );

});