export function initializeYouTube(root = document) {
  for (const card of root.querySelectorAll('.youtube-card[data-youtube-src]')) {
    if (card.dataset.youtubeReady) continue;
    const source = new URL(card.dataset.youtubeSrc);
    if (source.origin !== 'https://www.youtube-nocookie.com' ||
        !/^\/embed\/[A-Za-z0-9_-]{11}$/.test(source.pathname)) continue;
    const button = card.querySelector('button');
    const image = card.querySelector('img');
    if (!button) continue;
    card.dataset.youtubeReady = 'true';
    if (image) {
      const hideImage = () => { image.hidden = true; };
      image.addEventListener('error', hideImage);
      if (image.complete && !image.naturalWidth) hideImage();
    }
    button.hidden = false;
    button.addEventListener('click', () => {
      if (button.disabled) return;
      const frame = root.createElement('iframe');
      source.searchParams.set('autoplay', '1');
      frame.src = source.href;
      frame.title = card.dataset.youtubeTitle || 'YouTube 영상';
      frame.allow = 'autoplay; encrypted-media; gyroscope; picture-in-picture; web-share';
      frame.allowFullscreen = true;
      frame.referrerPolicy = 'strict-origin-when-cross-origin';
      frame.tabIndex = 0;
      card.append(frame);
      button.disabled = true;
      button.hidden = true;
      if (image) image.hidden = true;
      frame.focus();
    });
  }
}

if (typeof document !== 'undefined') initializeYouTube();
