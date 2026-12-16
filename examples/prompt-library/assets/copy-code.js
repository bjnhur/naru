export function initializeCopy(root = document, clipboard = globalThis.navigator?.clipboard) {
  for (const code of root.querySelectorAll('[data-copy-content] pre > code')) {
    const pre = code.parentElement;
    if (pre.dataset.copyReady || !code.textContent.length) continue;
    pre.dataset.copyReady = 'true';
    const controls = root.createElement('div');
    controls.className = 'copy-code-controls';
    const status = root.createElement('span');
    status.setAttribute('role', 'status');
    status.setAttribute('aria-live', 'polite');
    if (!clipboard?.writeText) {
      status.textContent = '내용을 선택해 직접 복사해 주세요.';
      controls.append(status);
      pre.before(controls);
      continue;
    }
    const button = root.createElement('button');
    button.type = 'button';
    button.textContent = '코드 복사';
    let reset;
    button.addEventListener('click', async () => {
      if (button.disabled) return;
      clearTimeout(reset);
      status.textContent = '';
      button.disabled = true;
      try {
        await clipboard.writeText(code.textContent);
        status.textContent = '복사했습니다.';
        reset = setTimeout(() => { status.textContent = ''; }, 3000);
      } catch {
        status.textContent = '복사하지 못했습니다. 내용을 선택해 직접 복사해 주세요.';
      } finally {
        button.disabled = false;
      }
    });
    controls.append(button, status);
    pre.before(controls);
  }
}

if (typeof document !== 'undefined') initializeCopy();
