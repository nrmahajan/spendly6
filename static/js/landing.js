// "See how it works" video modal
(function () {
    var openLink = document.getElementById('video-open');
    var modal = document.getElementById('video-modal');
    var closeButton = document.getElementById('video-close');
    var frame = document.getElementById('video-frame');

    openLink.addEventListener('click', function (event) {
        event.preventDefault();

        var video = document.createElement('iframe');
        video.src = modal.dataset.videoSrc;
        video.title = 'How Spendly works';
        video.allow = 'encrypted-media; picture-in-picture; fullscreen';
        video.allowFullscreen = true;
        video.referrerPolicy = 'strict-origin-when-cross-origin';
        frame.replaceChildren(video);

        modal.showModal();
    });

    function closeModal() {
        // Removing the iframe is what stops the video
        frame.replaceChildren();
        modal.close();
    }

    closeButton.addEventListener('click', closeModal);

    // A click on the dimmed area outside the box targets the dialog itself
    modal.addEventListener('click', function (event) {
        if (event.target === modal) {
            closeModal();
        }
    });

    // The Escape key closes a dialog without going through closeModal
    modal.addEventListener('close', function () {
        // This event arrives late, so skip it if the modal has been reopened
        if (!modal.open) {
            frame.replaceChildren();
        }
    });
})();
