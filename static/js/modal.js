showModal = function(id) {
  return new Promise((resolve) => {
    const modal = document.getElementById(id);
    const overlay = document.querySelector(`[data-modal-overlay="${id}"]`);
    const buttons = modal.querySelectorAll('[data-modal-index]');

    let settled = false;

    function cleanup(result) {
      if (settled) return;
      settled = true;

      buttons.forEach(btn =>
        btn.removeEventListener('click', onButton)
      );
      overlay.removeEventListener('click', onCancel);
      document.removeEventListener('keydown', onKey);

      closeModal(id);
      resolve(result);
    }

    function onButton(e) {
      const index = Number(e.currentTarget.dataset.modalIndex);
      cleanup(index);
    }

    function onCancel() {
      cleanup(-1);
    }

    function onKey(e) {
      if (e.key === 'Escape') {
        cleanup(-1);
      }
    }

    buttons.forEach(btn =>
      btn.addEventListener('click', onButton)
    );
    overlay.addEventListener('click', onCancel);
    document.addEventListener('keydown', onKey);

    openModal(id);
    buttons[0]?.focus();
  });
}

function openModal(id) {
    const modal = document.getElementById(id);
    const overlay = document.getElementById(id + '-overlay');
    if (modal && overlay) {
        modal.classList.add('active');
        overlay.classList.add('active');
    }
}

// Hide the modal (remove "active" class)
function closeModal(id) {
    const modal = document.getElementById(id);
    const overlay = document.getElementById(id + '-overlay');
    if (modal && overlay) {
        modal.classList.remove('active');
        overlay.classList.remove('active');
    }
}