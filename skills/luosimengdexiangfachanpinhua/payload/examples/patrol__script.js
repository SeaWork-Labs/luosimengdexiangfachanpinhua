/* 设备巡检移动端原型 · 交互脚本
 * 声明式驱动：data-page / data-state / data-open / data-close / data-submit / data-toast
 */

(function () {
  'use strict';

  var toastEl = document.getElementById('toast');
  var titleEl = document.getElementById('page-title');
  var backBtn = document.getElementById('btn-back');
  var actionBar = document.getElementById('action-submit');
  var offlineBar = document.getElementById('offline-bar');
  var main = document.querySelector('main');
  var mask = document.querySelector('.mask');
  var roleSelect = document.getElementById('role-select');
  var pages = document.querySelectorAll('.page');
  var tabs = document.querySelectorAll('.tab');
  var timer = null;
  var lastPhotoSlot = null;

  function toast(msg) {
    if (!toastEl || !msg) return;
    toastEl.textContent = msg;
    toastEl.classList.add('show');
    clearTimeout(timer);
    timer = setTimeout(function () { toastEl.classList.remove('show'); }, 2200);
  }

  function go(id) {
    var target = document.getElementById(id);
    if (!target) return;
    Array.prototype.forEach.call(pages, function (p) {
      p.classList.toggle('active', p.id === id);
    });
    titleEl.textContent = target.getAttribute('data-title') || '';
    backBtn.style.visibility = (id === 'page-inspect') ? 'visible' : 'hidden';
    actionBar.style.display = (id === 'page-inspect') ? 'flex' : 'none';
    Array.prototype.forEach.call(tabs, function (t) {
      t.classList.toggle('active', t.getAttribute('data-page') === id);
    });
    main.scrollTop = 0;
  }

  function openSheet(id) {
    var sheet = document.getElementById(id);
    if (!sheet) return;
    mask.classList.add('open');
    sheet.classList.add('open');
  }

  function closeSheets() {
    mask.classList.remove('open');
    Array.prototype.forEach.call(document.querySelectorAll('.sheet'), function (s) {
      s.classList.remove('open');
    });
  }

  function showState(id) {
    Array.prototype.forEach.call(document.querySelectorAll('.state'), function (el) {
      if (el.id === id) el.classList.add('active');
    });
  }

  /* 检查项：数值是否超出正常范围 */
  function refreshNumeric(item) {
    var max = parseFloat(item.getAttribute('data-max'));
    var v = parseFloat(item.value);
    var ci = item.closest('.check-item');
    if (!ci) return;
    var over = !isNaN(v) && v > max;
    ci.classList.toggle('has-warn', over);
    return over;
  }

  /* 检查项：合格/不合格切换 */
  function setSeg(btn) {
    var seg = btn.closest('[data-seg]');
    Array.prototype.forEach.call(seg.querySelectorAll('.seg-btn'), function (b) {
      b.classList.remove('active');
    });
    btn.classList.add('active');
    var box = seg.parentElement.querySelector('.defect-box');
    if (box) box.classList.toggle('open', btn.getAttribute('data-val') === 'ng');
  }

  /* 提交校验：返回 {ok, warnCount, firstError} */
  function validateInspect() {
    var form = document.getElementById('inspect-form');
    var ok = true;
    var warnCount = 0;
    var firstError = null;

    Array.prototype.forEach.call(form.querySelectorAll('.num-input'), function (inp) {
      if (refreshNumeric(inp)) warnCount++;
    });

    Array.prototype.forEach.call(form.querySelectorAll('.check-item'), function (ci) {
      var seg = ci.querySelector('[data-seg]');
      if (!seg) return;
      var isNg = seg.querySelector('.seg-btn.active[data-val="ng"]');
      var box = ci.querySelector('.defect-box');
      if (!isNg || !box) return;

      var ta = box.querySelector('.textarea');
      var slot = box.querySelector('.photo-slot');
      var descOk = ta && ta.value.trim().length > 0;
      var photoOk = slot && slot.classList.contains('filled');

      ta.closest('.field').classList.toggle('has-error', !descOk);
      slot.closest('.field').classList.toggle('has-error', !photoOk);

      if (!descOk && !firstError) firstError = ta;
      if (!photoOk && !firstError) firstError = slot;
      if (!descOk || !photoOk) ok = false;
    });

    return { ok: ok, warnCount: warnCount, firstError: firstError };
  }

  /* 异常列表筛选 */
  function filterDefects(key) {
    var items = document.querySelectorAll('#defects-list .list-item');
    var shown = 0;
    Array.prototype.forEach.call(items, function (it) {
      var match = (key === 'all') || (it.getAttribute('data-status') === key);
      it.classList.toggle('hide', !match);
      if (match) shown++;
    });
    document.getElementById('defects-empty').classList.toggle('active', shown === 0);
    document.getElementById('defects-list').classList.toggle('active', shown > 0);
  }

  /* 表单内校验：sheet 里带 data-required 的字段 */
  function validateSheet(scope) {
    var ok = true;
    var firstBad = null;
    Array.prototype.forEach.call(scope.querySelectorAll('[data-required]'), function (el) {
      var bad = !String(el.value || '').trim();
      var field = el.closest('.field');
      if (field) field.classList.toggle('has-error', bad);
      if (bad && !firstBad) firstBad = el;
    });
    if (firstBad) firstBad.focus();
    return !firstBad;
  }

  document.addEventListener('click', function (e) {
    var t = e.target.closest('[data-page],[data-state],[data-open],[data-close],[data-submit],[data-toast],[data-filter],[data-toggle-offline],[data-demo-fill],[data-shot],[data-seg] .seg-btn,.seg-btn');
    if (!t) return;

    /* 分段控件 */
    if (t.classList.contains('seg-btn')) {
      setSeg(t);
      return;
    }

    /* 页面跳转 */
    if (t.hasAttribute('data-page')) {
      go(t.getAttribute('data-page'));
    }

    /* 状态切换 */
    if (t.hasAttribute('data-state')) {
      var target = t.getAttribute('data-state');
      Array.prototype.forEach.call(document.querySelectorAll('.state'), function (el) {
        el.classList.remove('active');
      });
      showState(target);
    }

    /* 离线条 */
    if (t.hasAttribute('data-toggle-offline')) {
      offlineBar.style.display = (offlineBar.style.display === 'none') ? 'flex' : 'none';
    }

    /* 打开弹层（拍照需记住来源槽位） */
    if (t.hasAttribute('data-open')) {
      if (t.classList.contains('photo-slot')) lastPhotoSlot = t;
      openSheet(t.getAttribute('data-open'));
    }

    if (t.hasAttribute('data-close')) closeSheets();

    /* 拍照完成 */
    if (t.hasAttribute('data-shot')) {
      if (lastPhotoSlot) {
        lastPhotoSlot.classList.add('filled');
        lastPhotoSlot.querySelector('span').textContent = '已拍摄';
        var fld = lastPhotoSlot.closest('.field');
        if (fld) fld.classList.remove('has-error');
        lastPhotoSlot = null;
      }
      closeSheets();
      toast('照片已保存，水印已叠加');
    }

    /* sheet 提交 */
    if (t.hasAttribute('data-submit')) {
      var sheet = document.getElementById(t.getAttribute('data-submit'));
      if (sheet && !validateSheet(sheet)) {
        toast('请完善必填项');
        return;
      }
      closeSheets();
      toast('已指派并通知处理人');
    }

    /* 筛选 */
    if (t.hasAttribute('data-filter')) {
      Array.prototype.forEach.call(document.querySelectorAll('.chip'), function (c) {
        c.classList.remove('active');
      });
      t.classList.add('active');
      filterDefects(t.getAttribute('data-filter'));
    }

    /* 演示：制造一个未填必填的不合格项 */
    if (t.hasAttribute('data-demo-fill')) {
      var items = document.querySelectorAll('#inspect-form .check-item');
      var third = items[2];
      if (third) {
        setSeg(third.querySelector('.seg-btn[data-val="ng"]'));
        var box = third.querySelector('.defect-box');
        if (box) box.scrollIntoView({ block: 'center' });
        toast('已把第 3 项设为不合格，直接点提交可看校验拦截');
      }
    }

    if (t.hasAttribute('data-toast')) toast(t.getAttribute('data-toast'));
  });

  /* 数值输入实时校验 */
  document.addEventListener('input', function (e) {
    if (e.target.classList.contains('num-input')) refreshNumeric(e.target);
  });

  /* 缺陷等级：选紧急时提示设备将停用 */
  document.addEventListener('change', function (e) {
    var sel = e.target;
    if (sel.hasAttribute && sel.hasAttribute('data-severity')) {
      var warn = sel.closest('.field').querySelector('.critical-warn');
      if (warn) warn.classList.toggle('show', sel.value === 'critical');
    }
  });

  /* 提交巡检记录 */
  var submitBtn = document.getElementById('btn-submit');
  if (submitBtn) {
    submitBtn.addEventListener('click', function () {
      var r = validateInspect();
      if (!r.ok) {
        toast('不合格项需填写描述并现场拍照');
        if (r.firstError) r.firstError.scrollIntoView({ block: 'center' });
        return;
      }
      go('page-tasks');
      if (r.warnCount > 0) {
        toast('已提交，自动生成 ' + r.warnCount + ' 条异常记录');
      } else if (offlineBar.style.display !== 'none') {
        toast('已暂存本地，联网后自动同步');
      } else {
        toast('巡检记录已提交');
      }
    });
  }

  /* 返回 */
  backBtn.addEventListener('click', function () { go('page-tasks'); });
  mask.addEventListener('click', closeSheets);
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') closeSheets();
  });

  /* 角色切换：Tab 与默认首页随角色变化 */
  function applyRole(role) {
    Array.prototype.forEach.call(tabs, function (t) {
      var r = t.getAttribute('data-role');
      t.classList.toggle('hide', !!r && r !== role);
    });
    go(role === '班长' ? 'page-board' : 'page-tasks');
  }

  roleSelect.addEventListener('change', function () {
    applyRole(roleSelect.value);
    toast('已切换为「' + roleSelect.value + '」');
  });

  /* 初始化 */
  Array.prototype.forEach.call(document.querySelectorAll('.num-input'), refreshNumeric);
  applyRole(roleSelect.value);
})();
