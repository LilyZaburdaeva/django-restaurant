document.addEventListener('DOMContentLoaded', () => {
    const form = document.querySelector('form.support-form');
    if (!form) return;

    form.addEventListener('submit', (e) => {
        const message = form.querySelector('#id_message');
        const title = form.querySelector('#id_title');

        if (message && message.value.trim().length < 20) {
            e.preventDefault();
            alert('Описание должно содержать не менее 20 символов!');
            message.focus();
            return;
        }

        if (title && title.value.trim().length < 5) {
            e.preventDefault();
            title.classList.add('invalid');
            alert('Тема должна содержать не менее 5 символов!');
            title.focus();
        } else if (title) {
            title.classList.remove('invalid');
        }
    });
});