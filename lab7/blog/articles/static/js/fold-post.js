$(document).ready(function () {
    $('.fold-button').click(function (e) {
        e.preventDefault();

        var post = $(this).parents('.one-post');

        if (post.hasClass('folded')) {
            post.removeClass('folded');
            $(this).text('свернуть');
        } else {
            post.addClass('folded');
            $(this).text('развернуть');
        }
    });
});