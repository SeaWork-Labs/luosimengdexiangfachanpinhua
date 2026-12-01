/* 原型交互基础库 · 原生 JS，无依赖 */
(function () {
  'use strict';

  /* 状态区切换：showState('st-empty') */
  window.showState = function (id) {
    document.querySelectorAll('.state').forEach(function (el) {
      el.classList.toggle('active', el.id === id);
    });
  };

  /* 弹窗：data-open="modal-id" / data-close */
  window.openModal = function (id) {
    var m = document.getElementById(id);
    if (!m) return;
    m.classList.add('open');
    var mask = document.getElementById('mask');
    if (mask) mask.classList.add('open');
  };

  window.closeAll = function () {
    document.querySelectorAll('.modal').forEach(function (m) { m.classList.remove('open'); });
    var mask = document.getElementById('mask');
    if (mask) mask.classList.remove('open');
    document.querySelectorAll('.field').forEach(function (f) { f.classList.remove('has-error'); });
  };

  /* 表单校验：data-submit="modal-id"，校验失败时给 .field 加 has-error */
  window.submitForm = function (id, okMsg) {
    var modal = document.getElementById(id);
    if (!modal) return;
    var bad = false;
    modal.querySelectorAll('input,select,textarea').forEach(function (inp) {
      if (inp.type === 'file' || inp.type === 'hidden') return;
      var field = inp.closest('.field');
      if (!field) return;
      if (!String(inp.value || '').trim()) { field.classList.add('has-error'); bad = true; }
    });
    if (bad) return;
    closeAll();
    toast(okMsg || '保存成功');
  };

  /* Toast */
  var timer;
  window.toast = function (msg) {
    var t = document.getElementById('toast');
    if (!t) return;
    t.textContent = msg;
    t.classList.add('show');
    clearTimeout(timer);
    timer = setTimeout(function () { t.classList.remove('show'); }, 2000);
  };

  /* Tab 切换（页面内） */
  window.switchTab = function (groupId, tabId) {
    var group = document.getElementById(groupId);
    if (!group) return;
    group.querySelectorAll('[data-tab]').forEach(function (el) {
      el.classList.toggle('active', el.getAttribute('data-tab') === tabId);
    });
    group.querySelectorAll('[data-panel]').forEach(function (el) {
      el.classList.toggle('active', el.getAttribute('data-panel') === tabId);
    });
  };

  /* 角色切换后的按钮/列显隐：data-role="管理员,运营" */
  window.applyRole = function (role) {
    document.querySelectorAll('[data-role]').forEach(function (el) {
      var allow = (el.getAttribute('data-role') || '').split(',').map(function (s) { return s.trim(); });
      el.style.display = allow.indexOf(role) >= 0 ? '' : 'none';
    });
  };

  document.addEventListener('click', function (e) {
    var openEl = e.target.closest('[data-open]');
    if (openEl) { openModal(openEl.getAttribute('data-open')); }

    if (e.target.closest('[data-close]')) {
      var toastEl = e.target.closest('[data-toast]');
      closeAll();
      if (toastEl) toast(toastEl.getAttribute('data-toast'));
    }

    var subEl = e.target.closest('[data-submit]');
    if (subEl) submitForm(subEl.getAttribute('data-submit'), subEl.getAttribute('data-ok'));

    var toastEl2 = e.target.closest('[data-toast]:not([data-close])');
    if (toastEl2) toast(toastEl2.getAttribute('data-toast'));

    if (e.target.id === 'mask') closeAll();
  });

  document.addEventListener('change', function (e) {
    if (e.target.hasAttribute('data-toast-onchange')) toast('已切换为：' + e.target.value);
    if (e.target.hasAttribute('data-role-switch')) applyRole(e.target.value);
  });

  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeAll();
  });
})();
