(() => {
  const key = 'mizki-color-theme';
  const root = document.documentElement;

  function savedTheme() {
    try {
      return localStorage.getItem(key);
    } catch {
      return null;
    }
  }

  function applyTheme(value) {
    const theme = value === 'light' || value === 'system' ? value : 'dark';
    root.dataset.theme = theme;
    return theme;
  }

  applyTheme(savedTheme());

  document.addEventListener('DOMContentLoaded', () => {
    const control = document.querySelector('[data-theme-control]');
    const select = control.querySelector('[data-theme-select]');
    select.value = root.dataset.theme;
    control.hidden = false;

    select.addEventListener('change', () => {
      const theme = applyTheme(select.value);
      try {
        localStorage.setItem(key, theme);
      } catch {
        // The current page can still use the selected theme.
      }
    });

    window.addEventListener('storage', (event) => {
      if (event.key === key || event.key === null) {
        select.value = applyTheme(savedTheme());
      }
    });
  });
})();
