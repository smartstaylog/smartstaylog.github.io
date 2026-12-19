/* ==========================================================================
   트래블코드 — 공통 스크립트
   1) 할인코드 복사(클립보드 + 폴백)
   2) 카테고리 필터
   3) 공유(링크 복사)
   4) 결제 금액별 최대 할인 계산기 (STEP 1 할인코드 + STEP 2 결제수단 조합)
   ========================================================================== */
(function () {
  "use strict";

  var DATA = window.TC_DATA || { entries: [], otas: {}, rateKrwPerUsd: 1346 };
  var IS_EN = (document.documentElement.lang || "").toLowerCase().indexOf("en") === 0;
  var RATE = DATA.rateKrwPerUsd || 1346;
  var MINOR = { KRW: 0, USD: 2 };

  /* ---------- util ---------- */
  function $(sel, root) { return (root || document).querySelector(sel); }
  function $all(sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); }

  function toast(msg) {
    var el = $("#tc-toast");
    if (!el) {
      el = document.createElement("div");
      el.id = "tc-toast";
      el.className = "toast";
      el.setAttribute("role", "status");
      document.body.appendChild(el);
    }
    el.textContent = msg;
    el.classList.add("is-show");
    clearTimeout(el._t);
    el._t = setTimeout(function () { el.classList.remove("is-show"); }, 1700);
  }

  function copyText(text) {
    if (navigator.clipboard && window.isSecureContext) {
      return navigator.clipboard.writeText(text).catch(function () { return legacyCopy(text); });
    }
    return Promise.resolve(legacyCopy(text));
  }
  function legacyCopy(text) {
    try {
      var ta = document.createElement("textarea");
      ta.value = text;
      ta.setAttribute("readonly", "");
      ta.style.position = "fixed";
      ta.style.left = "-9999px";
      document.body.appendChild(ta);
      ta.select();
      var ok = document.execCommand("copy");
      document.body.removeChild(ta);
      return ok;
    } catch (e) { return false; }
  }

  function floorToMinor(value, cur) {
    var f = Math.pow(10, MINOR[cur] == null ? 0 : MINOR[cur]);
    return Math.floor(value * f + 1e-9) / f;
  }
  function fmtMoney(v, cur) {
    if (cur === "USD") {
      var rounded = Math.round(v * 100) / 100;
      var s = rounded.toLocaleString("en-US", { minimumFractionDigits: rounded % 1 === 0 ? 0 : 2, maximumFractionDigits: 2 });
      return "$" + s;
    }
    return Math.round(v).toLocaleString("ko-KR") + "원";
  }
  function fmtKRW(v) { return Math.round(v).toLocaleString("ko-KR") + "원"; }
  function toCur(amount, fromCur, toCur_) {
    if (!amount || fromCur === toCur_) return amount || 0;
    if (fromCur === "KRW" && toCur_ === "USD") return amount / RATE;
    if (fromCur === "USD" && toCur_ === "KRW") return amount * RATE;
    return amount;
  }
  function esc(s) {
    return String(s == null ? "" : s).replace(/[&<>"']/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c];
    });
  }

  /* ---------- copy (event delegation) ---------- */
  document.addEventListener("click", function (ev) {
    var chip = ev.target.closest ? ev.target.closest(".code-chip[data-code]") : null;
    if (!chip) return;
    var code = chip.getAttribute("data-code");
    if (!code) return;
    copyText(code).then(function (ok) {
      if (ok === false) { toast(IS_EN ? "Copy failed. Press and hold the code to copy it." : "복사에 실패했어요. 코드를 길게 눌러 직접 복사해 주세요."); return; }
      chip.classList.add("is-copied");
      clearTimeout(chip._t);
      chip._t = setTimeout(function () { chip.classList.remove("is-copied"); }, 1800);
      toast(IS_EN ? code + " copied!" : code + " 복사됨!");
    });
  });

  /* ---------- share ---------- */
  var shareBtn = $("#shareBtn");
  if (shareBtn) {
    shareBtn.addEventListener("click", function () {
      var url = location.href;
      if (navigator.share) {
        navigator.share({ title: document.title, url: url }).catch(function () {});
        return;
      }
      copyText(url).then(function () {
        toast(IS_EN ? "Link copied!" : "링크가 복사됐어요!");
        var lbl = shareBtn.querySelector(".share-label");
        if (lbl) {
          var old = lbl.textContent;
          lbl.textContent = IS_EN ? "Copied" : "복사됨";
          setTimeout(function () { lbl.textContent = old; }, 1600);
        }
      });
    });
  }

  /* ---------- category filters ---------- */
  var filterChips = $all(".filter-chip");
  if (filterChips.length) {
    filterChips.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var f = btn.getAttribute("data-filter");
        filterChips.forEach(function (b) { b.classList.toggle("is-active", b === btn); b.setAttribute("aria-pressed", b === btn ? "true" : "false"); });
        $all(".code-card[data-cat]").forEach(function (card) {
          var cats = (card.getAttribute("data-cat") || "").split(",");
          card.classList.toggle("is-hidden", f !== "all" && cats.indexOf(f) === -1);
        });
        $all(".code-group").forEach(function (group) {
          var visible = group.querySelectorAll(".code-card:not(.is-hidden)").length;
          group.style.display = visible ? "" : "none";
          var c = group.querySelector(".g-count");
          if (c) c.textContent = visible + "개";
        });
      });
    });
  }

  /* ======================================================================
     계산기
     ====================================================================== */
  var calcRoot = $("#calc");
  if (!calcRoot) return;

  var elOta = $("#calcOta");
  var elCurBtns = $all(".cur-toggle button", calcRoot);
  var elAmount = $("#calcAmount");
  var elClear = $("#calcClear");
  var elDest = $("#calcDest");
  var elCard = $("#calcCard");
  var elResult = $("#calcResult");
  var elQuick = $all(".calc-quick button", calcRoot);

  var activeCurBtn = calcRoot.querySelector(".cur-toggle button.is-active");
  var state = {
    ota: elOta ? elOta.value : (calcRoot.getAttribute("data-ota") || "all"),
    cur: (activeCurBtn && activeCurBtn.getAttribute("data-cur")) || "KRW",
    amount: 100000,
    dest: "",
    card: "all"
  };

  var OTA_NAMES = { trip: "트립닷컴", klook: "클룩", kkday: "KKday", agoda: "아고다", booking: "부킹닷컴", expedia: "익스피디아", hotels: "호텔스닷컴", aliexpress: "알리익스프레스" };
  var CAT_NAMES = { hotel: "호텔·숙소", flight: "항공권", activity: "투어·액티비티", transport: "교통·패스", car: "렌터카", airport: "공항픽업·샌딩", insurance: "여행자보험", package: "항공+호텔", all: "전 상품" };
  var CUR_LABEL = { KRW: "KRW 결제", USD: "USD 결제", ANY: "통화 무관" };

  function entryType(e) { return e.type || (e.company ? "card" : "coupon"); }

  function currencyOk(e, cur) {
    return e.currency === "ANY" || e.currency === cur;
  }
  function regionOk(e, dest) {
    if (e.region_rates) return true;
    if (!e.regions || !e.regions.length) return true;
    return !!dest && e.regions.indexOf(dest) !== -1;
  }
  function cardOk(e, card) {
    if (card === "all") return true;
    if (!e.company) return true;
    return e.company === card;
  }
  function pctFor(e, dest) {
    if (e.region_rates) {
      var sp = e.region_rates.special || {};
      if (dest && sp[dest] != null) return sp[dest];
      return e.region_rates.default;
    }
    return e.pct;
  }
  function minInCur(e, cur) {
    return toCur(e.min_krw || 0, "KRW", cur) + toCur(e.min_usd || 0, "USD", cur);
  }
  function capInCur(e, cur) {
    var c = toCur(e.cap_krw || 0, "KRW", cur) + toCur(e.cap_usd || 0, "USD", cur);
    return c > 0 ? c : Infinity;
  }
  function discountFor(e, base, cur, dest) {
    if (base <= 0) return 0;
    var disc = 0;
    if (e.tiers && e.tiers.length) {
      var best = 0;
      e.tiers.forEach(function (t) {
        var need = toCur(t.min_krw || 0, "KRW", cur) + toCur(t.min_usd || 0, "USD", cur);
        if (base >= need) best = Math.max(best, toCur(t.fixed_krw || 0, "KRW", cur) + toCur(t.fixed_usd || 0, "USD", cur));
      });
      disc = best;
    } else if (e.fixed_krw || e.fixed_usd) {
      disc = toCur(e.fixed_krw || 0, "KRW", cur) + toCur(e.fixed_usd || 0, "USD", cur);
    } else {
      var pct = pctFor(e, dest);
      if (pct) disc = base * pct / 100;
      var cap = capInCur(e, cur);
      if (isFinite(cap)) disc = Math.min(disc, cap);
    }
    disc = Math.min(disc, base);
    return floorToMinor(Math.max(0, disc), cur);
  }

  function eligible(e, st) {
    if (!e.calc) return false;
    if (st.ota !== "all" && e.ota !== st.ota) return false;
    if (!currencyOk(e, st.cur)) return false;
    if (!regionOk(e, st.dest)) return false;
    if (!cardOk(e, st.card)) return false;
    return true;
  }

  function evaluateSingle(e, st, type) {
    var base = st.amount;
    if (base < minInCur(e, st.cur)) return null;
    var disc = discountFor(e, base, st.cur, st.dest);
    if (disc <= 0) return null;
    var step = { rule: e, kind: type, discount: disc, before: base, after: floorToMinor(base - disc, st.cur) };
    return {
      total: disc,
      final: step.after,
      steps: [step],
      combo: false,
      cardCompany: e.company || null,
      key: e.id
    };
  }

  function evaluateCombo(c, k, st) {
    if (!c.stackable || !k.stackable) return null;
    if (c.ota !== k.ota) return null; // 같은 여행사 안에서만 STEP 1 + STEP 2 조합 가능
    if (st.amount < minInCur(c, st.cur)) return null;
    var d1 = discountFor(c, st.amount, st.cur, st.dest);
    if (d1 <= 0) return null;
    var rem = floorToMinor(st.amount - d1, st.cur);
    // 카드 혜택 최소 결제액은 할인 후 잔액 기준(공식 조건 '최종 결제금액' 기준)
    if (rem < minInCur(k, st.cur)) return null;
    var d2 = discountFor(k, rem, st.cur, st.dest);
    if (d2 <= 0) return null;
    var after = floorToMinor(rem - d2, st.cur);
    return {
      total: floorToMinor(d1 + d2, st.cur),
      final: after,
      steps: [
        { rule: c, kind: "coupon", discount: d1, before: st.amount, after: rem },
        { rule: k, kind: "card", discount: d2, before: rem, after: after }
      ],
      combo: true,
      cardCompany: k.company || null,
      key: c.id + "+" + k.id
    };
  }

  function findResults(st) {
    var list = DATA.entries.filter(function (e) { return eligible(e, st); });
    var coupons = list.filter(function (e) { return entryType(e) === "coupon"; });
    var cards = list.filter(function (e) { return entryType(e) === "card"; });

    var results = [];
    coupons.forEach(function (c) { var r = evaluateSingle(c, st, "coupon"); if (r) results.push(r); });
    cards.forEach(function (k) { var r = evaluateSingle(k, st, "card"); if (r) results.push(r); });
    coupons.forEach(function (c) {
      if (!c.stackable) return;
      cards.forEach(function (k) {
        if (!k.stackable || k.ota !== c.ota) return;
        var r = evaluateCombo(c, k, st);
        if (r) results.push(r);
      });
    });

    results.sort(function (a, b) {
      var sa = toCur(a.total, st.cur, "KRW");
      var sb = toCur(b.total, st.cur, "KRW");
      if (sb !== sa) return sb - sa;
      if (a.steps.length !== b.steps.length) return a.steps.length - b.steps.length;
      return 0;
    });

    // 같은 규칙 조합 중복 제거(예: 동일 코드 표현) 및 상위 정리
    var seen = {};
    var uniq = [];
    results.forEach(function (r) {
      var k = r.steps.map(function (s) { return s.rule.id; }).join("|");
      if (seen[k]) return;
      seen[k] = 1;
      r.idKey = k;
      uniq.push(r);
    });
    return { all: uniq, coupons: coupons.length, cards: cards.length };
  }

  function stepBadge(step) {
    var r = step.rule;
    if (step.kind === "coupon") {
      if (r.code) return '<button type="button" class="code-chip" data-code="' + esc(r.code) + '" aria-label="' + esc(r.code) + ' 복사"><span>' + esc(r.code) + '</span><span class="code-copy">복사</span><span class="code-done">복사됨</span></button>';
      return '<span class="tag tag-kind">' + (r.kind === "coupon" ? "쿠폰 받기" : "자동 적용") + '</span>';
    }
    if (r.code) return '<button type="button" class="code-chip" data-code="' + esc(r.code) + '" aria-label="' + esc(r.code) + ' 복사"><span>' + esc(r.code) + '</span><span class="code-copy">복사</span><span class="code-done">복사됨</span></button>';
    return '<span class="tag tag-card">' + esc(r.company || "카드 혜택") + "</span>";
  }

  function stepTitle(step) {
    var r = step.rule;
    if (step.kind === "card") {
      return (r.company ? r.company + " · " : "") + (r.kind === "payback" ? "월렛포인트 페이백" : (r.kind === "auto" ? "카드 자동 할인" : "카드 쿠폰")) + (r.code ? "" : "");
    }
    return r.title;
  }

  function resultMeta(r, st) {
    var last = r.steps[r.steps.length - 1].rule;
    var bits = [];
    bits.push(OTA_NAMES[last.ota] || last.ota);
    bits.push(CAT_NAMES[last.cat] || last.cat);
    if (last.regions && last.regions.length) bits.push("지역 한정");
    bits.push(CUR_LABEL[last.currency] || last.currency);
    var exp = last.expiry_text || (last.expiry ? fmtExpiry(last.expiry) : "");
    if (exp) bits.push(exp);
    return bits.map(function (b) { return '<span>' + esc(b) + '</span>'; }).join("");
  }

  function fmtExpiry(iso) {
    var p = String(iso).slice(0, 10).split("-");
    if (p.length !== 3) return iso;
    var y = +p[0], m = +p[1], d = +p[2];
    return (y === 2026 ? "" : y + "년 ") + m + "월 " + d + "일까지";
  }

  function renderResult(r, st) {
    var best = r.all[0];
    if (!best) {
      elResult.innerHTML = '<div class="calc-empty">이 조건에 맞는 유효 코드가 없습니다. 결제 통화(₩/$)나 여행지·카드 조건을 바꿔 보세요. 조건에 맞는 코드가 없으면 결제 화면의 최종 할인 금액을 직접 확인해 주세요.</div>';
      return;
    }
    var saveStr = fmtMoney(best.total, st.cur);
    var krwEq = st.cur === "USD" ? "· 약 " + fmtKRW(toCur(best.total, "USD", "KRW")) : "";
    var finalStr = fmtMoney(best.final, st.cur);

    var step1 = best.steps.filter(function (s) { return s.kind === "coupon"; })[0] || null;
    var step2 = best.steps.filter(function (s) { return s.kind === "card"; })[0] || null;
    var lastRule = best.steps[best.steps.length - 1].rule;

    var html = "";
    html += '<div class="calc-best">';
    html += '<div class="calc-best-top"><span class="calc-best-label">최대 할인 혜택</span><span class="calc-best-save">−' + esc(saveStr) + ' 절약' + (krwEq ? '<small>' + esc(krwEq) + '</small>' : '') + '</span></div>';
    html += '<p class="calc-best-title">' + esc(lastRule.title) + '</p>';
    html += '<p class="calc-best-benefit">' + esc(lastRule.benefit || "") + ' · 결제 예정 ' + esc(fmtMoney(st.amount, st.cur)) + ' → 예상 결제액 <strong>' + esc(finalStr) + '</strong></p>';
    html += '<div class="calc-steps">';
    html += '<div class="calc-step"><p class="step-label">STEP 1 · 할인코드</p><div class="step-val">' + (step1 ? stepBadge(step1) + ' <span>−' + esc(fmtMoney(step1.discount, st.cur)) + '</span>' : '<span class="tag">해당 없음 — 결제수단 혜택만</span>') + '</div></div>';
    html += '<div class="calc-step"><p class="step-label">STEP 2 · 결제수단</p><div class="step-val">' + (step2 ? stepBadge(step2) + ' <span>−' + esc(fmtMoney(step2.discount, st.cur)) + '</span>' : '<span class="tag">결제수단 제한 없음' + (lastRule.company ? " (" + esc(lastRule.company) + ")" : "") + '</span>') + '</div></div>';
    html += '</div>';
    html += '<div class="calc-best-meta">' + resultMeta(best, st) + '</div>';
    if (best.steps.length === 1 && step1 && lastRule.company) {
      html += '<p class="calc-best-meta">이 코드는 카드사 할인코드로 다른 할인과 중복 불가 — 단독 적용이 최선입니다.</p>';
    }
    if (best.combo) {
      html += '<p class="calc-best-meta">STEP 1 상품 쿠폰 적용 후 남은 금액에 STEP 2 결제수단 혜택을 적용한 조합입니다.</p>';
    }
    html += '<div class="calc-best-actions">';
    if (lastRule.code) html += '<button type="button" class="code-chip" data-code="' + esc(lastRule.code) + '"><span>' + esc(lastRule.code) + '</span><span class="code-copy">복사</span><span class="code-done">복사됨</span></button>';
    if (lastRule.url) html += '<a class="btn btn-primary btn-sm" href="' + esc(lastRule.url) + '" target="_blank" rel="sponsored nofollow noopener">' + esc(OTA_NAMES[lastRule.ota] || "여기서") + '에서 사용 →</a>';
    html += '</div>';
    html += '<p class="calc-best-meta" style="margin:10px 0 0">조건: ' + esc((lastRule.conditions || []).slice(0, 3).join(" · ")) + '</p>';
    html += '</div>';

    var others = r.all.slice(1, 7);
    if (others.length) {
      html += '<div class="calc-list"><p class="calc-list-title">다음으로 유리한 조합</p>';
      others.forEach(function (item) {
        var lr = item.steps[item.steps.length - 1].rule;
        var stepsText = item.steps.map(function (s) {
          var rr = s.rule;
          return (rr.code || (s.kind === "coupon" ? "쿠폰" : (rr.company || "카드")));
        }).join(" + ");
        html += '<div class="calc-item">';
        html += '<div class="calc-item-main"><p class="calc-item-title">' + esc(lr.title) + (item.steps.length === 2 ? ' <span class="tag tag-kind">조합</span>' : '') + '</p>';
        html += '<p class="calc-item-meta"><span>' + esc(OTA_NAMES[lr.ota] || lr.ota) + '</span><span>' + esc(CAT_NAMES[lr.cat] || lr.cat) + '</span><span>' + esc(CUR_LABEL[lr.currency] || lr.currency) + '</span><span>' + esc(stepsText) + '</span></p></div>';
        html += '<div class="calc-item-save">−' + esc(fmtMoney(item.total, st.cur)) + '</div>';
        html += '<div class="calc-item-actions">' + (lr.code ? '<button type="button" class="code-chip" data-code="' + esc(lr.code) + '" aria-label="' + esc(lr.code) + ' 복사"><span>' + esc(lr.code) + '</span><span class="code-copy">복사</span><span class="code-done">복사됨</span></button>' : '') + '</div>';
        html += '</div>';
      });
      html += '</div>';
    }
    elResult.innerHTML = html;
  }

  function runCalc() {
    if (!elAmount) return;
    var raw = String(elAmount.value || "").replace(/[^0-9.]/g, "");
    if (state.cur === "KRW") raw = raw.replace(/\./g, "");
    var amt = parseFloat(raw);
    if (!isFinite(amt) || amt <= 0) {
      elResult.innerHTML = '<div class="calc-empty">결제 예정 금액을 입력하거나 위의 빠른 선택 버튼을 눌러 주세요. 금액에 맞는 유효 코드와 카드 혜택의 최대 절약 조합을 바로 계산합니다.</div>';
      return;
    }
    if (amt > 1e12) amt = 1e12;
    state.amount = state.cur === "KRW" ? Math.floor(amt) : Math.floor(amt * 100) / 100;
    var res = findResults(state);
    renderResult(res, state);
  }

  function updateQuickLabels() {
    var vals = state.cur === "KRW" ? [50000, 100000, 200000] : [50, 100, 200];
    elQuick.forEach(function (b, i) {
      var v = vals[i] != null ? vals[i] : b.getAttribute("data-amt");
      b.setAttribute("data-amt", String(v));
      b.textContent = state.cur === "KRW" ? Number(v).toLocaleString("ko-KR") + "원" : "$" + v;
    });
    if (elAmount) {
      elAmount.setAttribute("placeholder", state.cur === "KRW" ? "결제 예정 금액 (예: 100000)" : "결제 예정 금액 (예: 100)");
    }
  }

  function setAmount(amt) {
    state.amount = amt;
    if (elAmount) elAmount.value = state.cur === "KRW" ? String(Math.round(amt)) : String(amt);
    runCalc();
  }

  if (elOta) {
    elOta.addEventListener("change", function () { state.ota = elOta.value; runCalc(); });
  }
  elCurBtns.forEach(function (b) {
    b.addEventListener("click", function () {
      var newCur = b.getAttribute("data-cur");
      if (newCur === state.cur) return;
      var oldKRW = toCur(state.amount, state.cur, "KRW");
      state.cur = newCur;
      elCurBtns.forEach(function (x) {
        var on = x === b;
        x.classList.toggle("is-active", on);
        x.setAttribute("aria-pressed", on ? "true" : "false");
      });
      // 원화 금액을 기준으로 통화 전환 (예: 100,000원 → 약 $74)
      var converted = newCur === "USD" ? Math.max(1, Math.round(oldKRW / RATE)) : Math.round(oldKRW);
      if (oldKRW <= 0) converted = 0;
      updateQuickLabels();
      if (elAmount) elAmount.value = converted > 0 ? String(converted) : "";
      runCalc();
    });
  });
  if (elAmount) {
    elAmount.addEventListener("input", runCalc);
  }
  if (elClear) {
    elClear.addEventListener("click", function () { if (elAmount) elAmount.value = ""; runCalc(); });
  }
  elQuick.forEach(function (b) {
    b.addEventListener("click", function () { setAmount(Number(b.getAttribute("data-amt"))); });
  });
  if (elDest) elDest.addEventListener("change", function () { state.dest = elDest.value; runCalc(); });
  if (elCard) elCard.addEventListener("change", function () { state.card = elCard.value; runCalc(); });

  // 초기값: 페이지에 이미 입력된 값이 있으면 사용, 없으면 OTA 페이지·홈 모두 100,000원 예시로 시작
  if (elAmount && elAmount.value) {
    state.amount = parseFloat(String(elAmount.value).replace(/[^0-9.]/g, "")) || 100000;
  } else {
    state.amount = 100000;
    if (elAmount) elAmount.value = "100000";
  }
  if (elDest) state.dest = elDest.value || "";
  if (elCard) state.card = elCard.value || "all";
  if (elOta) state.ota = elOta.value || "all";
  updateQuickLabels();
  runCalc();
})();
