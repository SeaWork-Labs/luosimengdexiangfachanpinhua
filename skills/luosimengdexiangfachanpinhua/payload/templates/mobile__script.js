/* 移动端原型交互：声明式，改原型基本不用碰这里
 *
 * 可用属性：
 *   data-page="pageId"      切换页面（<section class="page" data-title="标题">），自动压入返回栈
 *   data-back               返回上一页（导航栏返回键、操作条取消键都用它）
 *   data-open="sheetId"     打开底部弹层
 *   data-close              关闭当前弹层（mask 上也可用）
 *   data-submit="sheetId"   提交：跑校验 -> 关弹层 -> Toast
 *   data-toast="文本"       弹一条提示
 *   data-state="stateId"    切换状态区（同一父容器内 .state 互斥；写 "loading" 也会找 #state-loading）
 *   data-tab                可选：Tab 高亮（Tab 由 .tabbar .tab 识别，写不写都行；
 *                           写了 data-page 就切页+高亮，不写就只高亮）
 *   data-offline            切换离线提示条
 *   data-role="角色名"      按角色显示/隐藏元素
 *   data-action             页面级：带此属性的页面才显示底部操作条
 *
 * 状态区命名约定：多页原型下 ID 必须全局唯一，用「页面名-状态名」，
 * 例如 home-loading / home-empty / home-list，不要两个页都叫 state-loading。
 */

(function () {
  'use strict';

  var main = document.querySelector('main');
  var toastEl = document.getElementById('toast');
  var mask = document.querySelector('.mask');
  var titleEl = document.getElementById('page-title');
  var backBtn = document.querySelector('.nav-back');
  var actionBar = document.querySelector('.action-bar');
  var offlineBar = document.getElementById('offline-bar');
  var pages = document.querySelectorAll('.page');
  var tabs = document.querySelectorAll('.tabbar .tab');
  var roleSelect = document.getElementById('role-select');

  var stack = [];
  var timer = null;

  function toast(msg) {
    if (!toastEl || !msg) return;
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(timer);
    timer = setTimeout(function () { toastEl.classList.remove('show'); }, 2000);
  }

  /* 切页后同步标题 / 返回键 / 操作条 / Tab 高亮 */
  function syncChrome(page) {
    if (titleEl) titleEl.textContent = page.getAttribute('data-title') || '';
    if (backBtn) backBtn.style.visibility = stack.length ? 'visible' : 'hidden';
    if (actionBar) actionBar.style.display = page.hasAttribute('data-action') ? 'flex' : 'none';
    var id = page.id;
    Array.prototype.forEach.call(tabs, function (t) {
      t.classList.toggle('active', t.getAttribute('data-page') === id);
    });
    if (main) main.scrollTop = 0;
  }

  function go(id, push) {
    var target = document.getElementById(id);
    if (!target || !target.classList.contains('page')) return;
    var cur = document.querySelector('.page.active');
    if (cur && cur !== target && push !== false) stack.push(cur.id);
    Array.prototype.forEach.call(pages, function (p) {
      p.classList.toggle('active', p === target);
    });
    syncChrome(target);
  }

  function back() {
    if (!stack.length) return;
    go(stack.pop(), false);
  }

  function openSheet(id) {
    var sheet = document.getElementById(id);
    if (!sheet || !mask) return;
    mask.classList.add('open');
    sheet.classList.add('open');
  }

  function closeSheets() {
    if (mask) mask.classList.remove('open');
    Array.prototype.forEach.call(document.querySelectorAll('.sheet'), function (s) {
      s.classList.remove('open');
    });
  }

  /* 状态区切换：在与目标同级的 .state 中互斥显示 */
  function showState(id) {
    var target = document.getElementById(id) || document.getElementById('state-' + id);
    if (!target) return;
    var scope = target.parentNode || document;
    Array.prototype.forEach.call(scope.querySelectorAll('.state'), function (el) {
      el.classList.toggle('active', el === target);
    });
  }

  function toggleOffline() {
    if (!offlineBar) return;
    offlineBar.classList.toggle('show');
  }

  /* 表单校验：带 required 的空值字段标红并聚焦第一个 */
  function validate(scope) {
    var fields = scope.querySelectorAll('.field');
    var firstBad = null;
    Array.prototype.forEach.call(fields, function (f) {
      var input = f.querySelector('[required]');
      if (!input) return;
      var bad = !String(input.value || '').trim();
      f.classList.toggle('has-error', bad);
      if (bad && !firstBad) firstBad = input;
    });
    if (firstBad) firstBad.focus();
    return !firstBad;
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-page],[data-back],[data-open],[data-close],[data-submit],[data-toast],[data-state],[data-tab],[data-offline],.tab');
    if (!t) return;

    if (t.hasAttribute('data-page')) {
      go(t.getAttribute('data-page'));
    } else if (Array.prototype.indexOf.call(tabs, t) >= 0) {
      /* 是 Tab 但没写 data-page（如扫码这类"动作型"Tab）：只高亮，不切页 */
      Array.prototype.forEach.call(tabs, function (b) { b.classList.remove('active'); });
      t.classList.add('active');
    }

    if (t.hasAttribute('data-back')) {
      back();
      return;
    }

    if (t.hasAttribute('data-state')) {
      showState(t.getAttribute('data-state'));
    }

    if (t.hasAttribute('data-offline')) {
      toggleOffline();
    }

    if (t.hasAttribute('data-open')) {
      openSheet(t.getAttribute('data-open'));
    }

    if (t.hasAttribute('data-close')) {
      closeSheets();
    }

    if (t.hasAttribute('data-submit')) {
      var id = t.getAttribute('data-submit');
      var sheet = document.getElementById(id);
      if (sheet && !validate(sheet)) {
        toast('请完善必填项');
        return;
      }
      closeSheets();
      toast('提交成功');
    }

    if (t.hasAttribute('data-toast')) {
      toast(t.getAttribute('data-toast'));
    }
  });

  if (mask) mask.addEventListener('click', closeSheets);

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (document.querySelector('.sheet.open')) closeSheets();
    else back();
  });

  /* 角色切换：给需要区分角色的元素加 data-role="角色名"
     切角色后清空返回栈，并跳到该角色的第一个 Tab（Tab 上加 data-role 即可） */
  if (roleSelect) {
    roleSelect.addEventListener('change', function () {
      var role = roleSelect.value;
      Array.prototype.forEach.call(document.querySelectorAll('[data-role]'), function (el) {
        el.style.display = el.getAttribute('data-role') === role ? '' : 'none';
      });
      stack.length = 0;
      var home = null;
      Array.prototype.forEach.call(tabs, function (t) {
        if (!home && t.getAttribute('data-role') === role && t.getAttribute('data-page')) home = t;
      });
      if (home) go(home.getAttribute('data-page'), false);
      toast('已切换为「' + role + '」');
    });
  }

  /* 初始化：按首屏页面刷新一次外观 */
  var first = document.querySelector('.page.active');
  if (first) syncChrome(first);

  /* 演示用：1.2 秒后从加载态切到正常内容，正式生成时删掉这段 */
  setTimeout(function () {
    var loading = document.querySelector('.page.active .state.active[id$="-loading"]');
    if (loading) showState(loading.id.replace(/-loading$/, '-list'));
  }, 1200);
})();
