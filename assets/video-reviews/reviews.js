(() => {
  const track = document.querySelector('.vr-track');
  const [prev, next] = document.querySelectorAll('.vr-nav button');
  const videos = [...track.querySelectorAll('video')];

  function updateNavigation() {
    prev.disabled = track.scrollLeft <= 1;
    next.disabled = track.scrollLeft + track.clientWidth >= track.scrollWidth - 1;
  }

  function move(direction) {
    const step = track.children[1].offsetLeft - track.children[0].offsetLeft;
    track.scrollBy({
      left: direction * step,
      behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'instant' : 'smooth'
    });
  }

  prev.onclick = () => move(-1);
  next.onclick = () => move(1);
  track.addEventListener('scroll', updateNavigation);
  new ResizeObserver(updateNavigation).observe(track);
  updateNavigation();

  const visibility = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting) entry.target.pause();
    }
  });

  for (const video of videos) {
    visibility.observe(video);
    const button = video.nextElementSibling;
    video.controls = false;
    button.hidden = false;
    button.onclick = () => {
      button.hidden = true;
      video.controls = true;
      video.focus({ preventScroll: true });
      video.play().catch(() => {
        // Keep the native controls available for retry.
        video.controls = true;
      });
    };
    video.onplay = () => {
      for (const other of videos) {
        if (other !== video) other.pause();
      }
    };
  }
})();
