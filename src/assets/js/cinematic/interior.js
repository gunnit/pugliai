import { a as e, i as t, n, o as r, r as i, t as a } from "./motion-D0x9o2OA.js";
// tools/cinematic/interior.js
var o = document.documentElement, s = matchMedia("(prefers-reduced-motion: reduce)"), c = matchMedia("(hover: hover) and (pointer: fine)"), l = matchMedia("(max-width: 719px)"), u = matchMedia("print"), d = document.querySelector(".motion-toggle"), f = document.querySelector(".motion-progress"), p = o.lang === "en", m = p ? {
	pause: "Pause effects",
	play: "Enable effects",
	reduced: "Reduced motion"
} : {
	pause: "Pausa effetti",
	play: "Attiva effetti",
	reduced: "Effetti ridotti"
}, h = "form, input, select, textarea, output, [contenteditable=\"true\"], [aria-live], [role=\"status\"], [role=\"alert\"], #resultsCard, .result-value", g = (e) => !e.closest(h) && !e.querySelector(h), _ = [
	.16,
	1,
	.3,
	1
], v = document.querySelector(".hero--cinematic, .page-head, .article-hero, .has-sticky-cta .hero, .success-hero"), y = document.querySelector(".lp-header__actions");
y && d && y.prepend(d);
var b = document.getElementById("prenota"), x = document.querySelector(".lp-sticky-cta");
b && x && new IntersectionObserver(([e]) => {
	x.hidden = e.isIntersecting;
}, { rootMargin: "-90px 0px -80px" }).observe(b);
for (let e of document.querySelectorAll(".table-wrap")) {
	let t = e.querySelector("table");
	if (!t) continue;
	let n = document.createElement("p");
	n.className = "table-hint", n.textContent = p ? "Scroll horizontally for all columns →" : "Scorri in orizzontale per leggere tutte le colonne →", n.hidden = !0, e.before(n);
	let r = e.hasAttribute("aria-label"), i = () => {
		if (n.hidden = e.scrollWidth <= e.clientWidth + 1, e.tabIndex = n.hidden ? -1 : 0, !r) {
			let n = t.caption?.textContent || t.querySelector("thead")?.innerText;
			e.setAttribute("role", "region"), e.setAttribute("aria-label", n?.trim() || (p ? "Data table" : "Tabella dati"));
		}
	}, a = new ResizeObserver(i);
	a.observe(e), a.observe(t), i();
}
var S = a(), C = !1, w = !1, T = [], E = /* @__PURE__ */ new Map(), D;
v?.matches(".page-head, .article-hero, .has-sticky-cta .hero") && (v.classList.add("motion-optical-hero"), D = v.querySelector(":scope > .motion-optical-layer"), D || (D = document.createElement("span"), D.className = "motion-optical-layer", D.setAttribute("aria-hidden", "true"), v.prepend(D)));
var O = v?.querySelector(".hero__text, .page-head__inner, .article-hero-content") || (v?.matches(".success-hero") ? v : null), k = O ? [...O.children].filter(g) : [], A = v?.querySelector(":scope > .hero__media > img"), j = [...document.querySelectorAll("main .section-head, main .card, main .step, main .stat, main .band__text, main .cta-band__inner, main .cta-box, main .article-content > h2, main .prose > h2")].filter((e) => g(e) && !v?.contains(e) && !e.parentElement.closest(".card, .cta-band__inner, .cta-box") && (!e.closest(".article-content, .prose") || e.matches("h2, .cta-box"))), M = [...document.querySelectorAll("main .photo-fig, main .band__media")].filter(g), N = [...document.querySelectorAll("main img.photo")].filter((e) => g(e) && !e.closest(".photo-fig, .band__media, .hero__media"));
for (let e of M.filter((e) => e.matches("figure"))) {
	let t = e.querySelector("img");
	if (!t) continue;
	let n = document.createElement("div");
	n.className = "motion-photo-window", t.before(n), n.append(t);
}
var P = [...document.querySelectorAll("main .card, main .hero__glass, main .cta-band__inner, main .cta-box")].filter((e) => g(e) && !e.closest(".article-content, .prose") && !e.parentElement.closest(".card, .cta-band__inner, .cta-box"));
function F(e) {
	for (let t of e) E.has(t) || E.set(t, t.getAttribute("style")), t.setAttribute("data-motion-node", "");
}
function I(t, n, r = {}) {
	let i = t instanceof Element ? [t] : [...t];
	if (!i.length) return null;
	F(i);
	let a = e(i, n, r);
	return T.push(() => a.cancel()), a;
}
function L(e, n, r, i = ["start end", "end start"]) {
	if (!e) return;
	let a = I(e, n, { ease: "linear" });
	T.push(t(a, {
		target: r,
		offset: i
	}));
}
function R() {
	T.reverse().forEach((e) => e()), T = [], E.forEach((e, t) => {
		e === null ? t.removeAttribute("style") : t.setAttribute("style", e);
	}), E.clear(), document.querySelectorAll(".motion-step-active").forEach((e) => e.classList.remove("motion-step-active"));
}
function z(t, n) {
	F([t]), t.classList.add("motion-tilt");
	let r, i = 0, a, o = () => {
		cancelAnimationFrame(i), r = null, a?.stop(), a = e(t, { transform: "rotateX(0deg) rotateY(0deg)" }, {
			duration: .32,
			ease: _
		});
	};
	t.addEventListener("pointerenter", () => {
		r = t.getBoundingClientRect();
	}, {
		signal: n,
		passive: !0
	}), t.addEventListener("pointermove", (n) => {
		if (t.matches(":focus-within")) return;
		r ||= t.getBoundingClientRect();
		let o = (n.clientX - r.left) / r.width - .5, s = (n.clientY - r.top) / r.height - .5;
		cancelAnimationFrame(i), i = requestAnimationFrame(() => {
			a?.stop(), a = e(t, { transform: `rotateX(${-s * 7}deg) rotateY(${o * 7}deg)` }, {
				duration: .2,
				ease: "easeOut"
			});
		});
	}, {
		signal: n,
		passive: !0
	}), t.addEventListener("pointerleave", o, {
		signal: n,
		passive: !0
	}), t.addEventListener("focusin", o, { signal: n }), T.push(() => {
		cancelAnimationFrame(i), a?.stop();
	});
}
function B() {
	R();
	let e = !S && !s.matches && !u.matches;
	if (o.dataset.motion = e ? "active" : s.matches ? "reduced" : "paused", d && (d.hidden = s.matches, d.disabled = s.matches, d.setAttribute("aria-pressed", String(!e)), d.querySelector(".motion-toggle-label").textContent = s.matches ? m.reduced : e ? m.pause : m.play, d.querySelector(".motion-toggle-icon").textContent = e ? "Ⅱ" : "▷"), !e || C || document.hidden) return;
	let n = l.matches;
	if (!w && window.scrollY < 100 && (I(k, {
		opacity: [.15, 1],
		transform: ["translateY(26px)", "translateY(0px)"]
	}, {
		duration: .7,
		delay: r(.075),
		ease: _
	}), w = !0), f) {
		let e = I(f, { transform: ["scaleX(0)", "scaleX(1)"] }, { ease: "linear" });
		T.push(t(e));
	}
	v && (L(A || D, { transform: ["translateY(0px) scale(1.16)", `translateY(${n ? 55 : 130}px) scale(1.26)`] }, v, ["start start", "end start"]), O && g(O) && L(O, { transform: ["translateY(0px)", `translateY(${n ? -24 : -55}px)`] }, v, ["start start", "end start"]));
	let a = /* @__PURE__ */ new WeakSet();
	T.push(i(j, (e) => {
		if (a.has(e)) return;
		a.add(e);
		let t = [...e.parentElement.children], n = e.matches(".card, .step, .stat") ? t.indexOf(e) % 4 * .055 : 0, r = !!e.closest(".article-content, .prose");
		I(e, P.includes(e) ? { opacity: [.12, 1] } : {
			opacity: [.12, 1],
			transform: [`translateY(${r ? 8 : 32}px)`, "translateY(0px)"]
		}, {
			duration: r ? .35 : .65,
			delay: n,
			ease: _
		}), e.matches(".step") && e.classList.add("motion-step-active");
	}, { margin: "0px 0px -30px 0px" }));
	for (let e of M) e.classList.add("motion-photo-frame"), L(e.querySelector("img"), { transform: ["translateY(-4%) scale(1.12)", "translateY(4%) scale(1.12)"] }, e);
	for (let e of N) L(e, { transform: [
		"perspective(1400px) translateY(28px) rotateY(-5deg) rotateX(4deg) scale(.95)",
		"perspective(1400px) translateY(0px) rotateY(0deg) rotateX(0deg) scale(1)",
		"perspective(1400px) translateY(-15px) rotateY(2deg) rotateX(-2deg) scale(.98)"
	] }, e);
	if (c.matches) {
		let e = new AbortController();
		T.push(() => e.abort()), P.forEach((t) => z(t, e.signal));
	}
}
document.querySelectorAll("details.faq__item").forEach((e) => {
	e.addEventListener("toggle", () => {
		let t = e.querySelector(".faq__a");
		e.open && t && g(t) && o.dataset.motion === "active" && !C && I(t, {
			opacity: [.25, 1],
			transform: ["translateY(-4px)", "translateY(0px)"]
		}, {
			duration: .2,
			ease: _
		});
	});
}), d?.addEventListener("click", () => {
	S = !S, n(S), B();
});
for (let e of [
	s,
	l,
	c,
	u
]) e.addEventListener("change", B);
document.addEventListener("visibilitychange", B), window.addEventListener("pagehide", () => {
	C = !0, R();
}), window.addEventListener("pageshow", (e) => {
	e.persisted && (S = a(), C = !1, B());
}), B();
