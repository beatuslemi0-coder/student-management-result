/* SMRS Public Landing Page logic */
(function () {
  const $ = (id) => document.getElementById(id);

  const LP_I18N = {
    en: {
      lpNavFeatures: "Features",
      lpNavHow: "How It Works",
      lpNavRoles: "Roles",
      lpNavStats: "Stats",
      lpNavRegister: "Register School",
      lpRegisterSchool: "Register School",
      lpSignInPortal: "Sign In / Portal",
      lpPill: "Academic Year 2026 • Next-Gen School Cloud",
      lpHeadlinePrefix: "One platform for",
      lpLead:
        "Glassmorphic school operations for Tanzanian institutions — results pipeline, real-time attendance, transparent TSh fees, and seven role-based workspaces in one refined system.",
      lpAccessPortal: "Access Portal / Login",
      lpRegisterYourSchool: "Register Your School",
      lpTrust1: "Built for multi-school governance",
      lpTrust2: "Offline-ready demo",
      lpTrust3: "EN / SW bilingual",
      lpMiniGradebook: "Gradebook snapshot",
      lpMiniReceipt: "Fee receipt",
      lpMiniAttend: "Present",
      lpMiniClass: "Form 2A today",
      lpStatSchools: "Partner Schools",
      lpStatStudents: "Active Students",
      lpStatResults: "Results Published",
      lpStatUptime: "System Uptime",
      lpFeaturesKicker: "Core system pillars",
      lpFeaturesTitle: "Everything a modern school needs — nothing it doesn’t.",
      lpFeaturesLead:
        "From mark entry to parent alerts, SMRS keeps academic and financial operations in one secure glass workspace.",
      lpFeat1t: "Automated Exam Pipeline",
      lpFeat1d:
        "Teachers submit marks, Head Teachers approve or return, School Admins publish — students and parents see only published results.",
      lpFeat2t: "Digital Attendance",
      lpFeat2d: "Daily class attendance with live status for teachers, and clear history for students and linked parents.",
      lpFeat3t: "TSh Fee Engine",
      lpFeat3d: "Record payments in Tanzanian Shillings, auto-update balances, and generate clean glassmorphic receipts.",
      lpFeat4t: "Parent & Staff Alerts",
      lpFeat4d: "Announcements and portal updates keep guardians and staff aligned without chasing paper notices.",
      lpMediaClass: "Classroom operations, digitized",
      lpMediaBooks: "Academic records that stay organized",
      lpRolesKicker: "Seven workspaces",
      lpRolesTitle: "Role-perfect portals for every stakeholder",
      lpRolesLead: "Click a role to preview capabilities, then try the live demo instantly.",
      lpTryDemo: "Try Demo as",
      lpHowKicker: "How it works",
      lpHowTitle: "From registration to full school cloud in three steps",
      lpStep1t: "School Registers Online",
      lpStep1d: "Submit school profile, region, and contact details through the public registration form.",
      lpStep2t: "Super Admin Approves & Sets Up",
      lpStep2d: "Platform governance reviews the request, activates the school, and prepares the tenant workspace.",
      lpStep3t: "Teachers, Students & Parents Connect",
      lpStep3d: "Staff enter marks and attendance; families follow results, fees, and announcements in their portals.",
      lpCtaTitle: "Ready to modernize your school?",
      lpCtaLead: "Register your institution for Super Admin review, or explore any of the seven role demos right now.",
      lpFooterTag: "Student Management & Result System — refined school cloud for Tanzania.",
      lpStatusOk: "All Systems Operational",
      lpFooterProduct: "Product",
      lpFooterAccess: "Access",
      lpFooterContact: "Contact",
      lpFooterRights: "Prototype for demonstration. Not production authentication.",
      lpBackHome: "Back to Home",
      tw1: "Smart Exam Results.",
      tw2: "Real-Time Attendance.",
      tw3: "Transparent Fee Tracking.",
      tw4: "Parent Transparency.",
      tw5: "Multi-School Governance."
    },
    sw: {
      lpNavFeatures: "Vipengele",
      lpNavHow: "Jinsi Inavyofanya Kazi",
      lpNavRoles: "Majukumu",
      lpNavStats: "Takwimu",
      lpNavRegister: "Sajili Shule",
      lpRegisterSchool: "Sajili Shule",
      lpSignInPortal: "Ingia / Portal",
      lpPill: "Mwaka wa Masomo 2026 • Wingu la Shule la Kizazi Kipya",
      lpHeadlinePrefix: "Jukwaa moja kwa",
      lpLead:
        "Uendeshaji wa shule wa kisasa kwa taasisi za Tanzania — mtiririko wa matokeo, mahudhurio ya papo hapo, ada za TSh zenye uwazi, na maeneo saba ya kazi kwa majukumu.",
      lpAccessPortal: "Fikia Portal / Ingia",
      lpRegisterYourSchool: "Sajili Shule Yako",
      lpTrust1: "Imeundwa kwa usimamizi wa shule nyingi",
      lpTrust2: "Onyesho linafanya kazi nje ya mtandao",
      lpTrust3: "Lugha mbili EN / SW",
      lpMiniGradebook: "Muhtasari wa alama",
      lpMiniReceipt: "Risiti ya ada",
      lpMiniAttend: "Yupo",
      lpMiniClass: "Kidato cha 2A leo",
      lpStatSchools: "Shule Washirika",
      lpStatStudents: "Wanafunzi Hai",
      lpStatResults: "Matokeo Yaliyochapishwa",
      lpStatUptime: "Upatikanaji wa Mfumo",
      lpFeaturesKicker: "Nguzo kuu za mfumo",
      lpFeaturesTitle: "Kila kitu shule ya kisasa inachohitaji — bila kuzidisha.",
      lpFeaturesLead:
        "Kutoka kuingiza alama hadi arifa za wazazi, SMRS inaweka shughuli za kitaaluma na fedha kwenye eneo moja salama.",
      lpFeat1t: "Mtiririko wa Mitihani Otomatiki",
      lpFeat1d:
        "Walimu wanawasilisha alama, Walimu Wakuu wanaidhinisha au kurudisha, Wasimamizi wanachapisha — wanafunzi na wazazi wanaona yaliyochapishwa tu.",
      lpFeat2t: "Mahudhurio ya Kidijitali",
      lpFeat2d: "Mahudhurio ya kila siku kwa walimu, na historia wazi kwa wanafunzi na wazazi waliohusishwa.",
      lpFeat3t: "Injini ya Ada za TSh",
      lpFeat3d: "Rekodi malipo kwa Shilingi ya Tanzania, sasisha madeni kiotomatiki, na unda risiti safi.",
      lpFeat4t: "Arifa kwa Wazazi na Wafanyakazi",
      lpFeat4d: "Matangazo na masasisho ya portal yanaweka walezi na wafanyakazi sawa bila karatasi.",
      lpMediaClass: "Uendeshaji wa darasa, kidijitali",
      lpMediaBooks: "Rekodi za kitaaluma zilizopangwa",
      lpRolesKicker: "Maeneo saba ya kazi",
      lpRolesTitle: "Milango sahihi kwa kila mdau",
      lpRolesLead: "Bofya jukumu kuona uwezo, kisha jaribu onyesho moja kwa moja.",
      lpTryDemo: "Jaribu Onyesho kama",
      lpHowKicker: "Jinsi inavyofanya kazi",
      lpHowTitle: "Kutoka usajili hadi wingu kamili la shule kwa hatua tatu",
      lpStep1t: "Shule Inajisajili Mtandaoni",
      lpStep1d: "Wasilisha wasifu wa shule, mkoa, na mawasiliano kupitia fomu ya umma.",
      lpStep2t: "Super Admin Anakubali na Kuandaa",
      lpStep2d: "Usimamizi wa jukwaa unakagua ombi, kuanzisha shule, na kuandaa eneo la kazi.",
      lpStep3t: "Walimu, Wanafunzi na Wazazi Wanaunganishwa",
      lpStep3d: "Wafanyakazi wanaingiza alama na mahudhurio; familia wanafuata matokeo, ada, na matangazo.",
      lpCtaTitle: "Uko tayari kuboresha shule yako?",
      lpCtaLead: "Sajili taasisi yako kwa ukaguzi wa Super Admin, au chunguza majukumu saba sasa hivi.",
      lpFooterTag: "Student Management & Result System — wingu la shule lililoboreshwa kwa Tanzania.",
      lpStatusOk: "Mifumo Yote Inafanya Kazi",
      lpFooterProduct: "Bidhaa",
      lpFooterAccess: "Ufikiaji",
      lpFooterContact: "Mawasiliano",
      lpFooterRights: "Onyesho la majaribio. Si uthibitishaji wa production.",
      lpBackHome: "Rudi Nyumbani",
      tw1: "Matokeo ya Mitihani Yenye Akili.",
      tw2: "Mahudhurio ya Papo Hapo.",
      tw3: "Ufuatiliaji wa Ada Wenye Uwazi.",
      tw4: "Uwazi kwa Wazazi.",
      tw5: "Usimamizi wa Shule Nyingi."
    }
  };

  const ROLES = [
    {
      id: "SUPER_ADMIN",
      titleEn: "Platform governance & school onboarding",
      titleSw: "Usimamizi wa jukwaa na usajili wa shule",
      pointsEn: [
        "Approve or reject pending school registrations",
        "Oversee all active schools system-wide",
        "Review system users and high-level reports",
        "Configure platform-level settings"
      ],
      pointsSw: [
        "Idhinisha au kataa maombi ya usajili wa shule",
        "Simamia shule zote zinazotumika kwenye mfumo",
        "Kagua watumiaji na ripoti za kiwango cha juu",
        "Sanidi mipangilio ya jukwaa"
      ]
    },
    {
      id: "SCHOOL_ADMIN",
      titleEn: "School operations command center",
      titleSw: "Kituo cha uendeshaji wa shule",
      pointsEn: [
        "Manage students, teachers, classes, and subjects",
        "Publish approved examination results",
        "Oversee fees, payments, and communication",
        "Generate school-level academic reports"
      ],
      pointsSw: [
        "Simamia wanafunzi, walimu, madarasa, na masomo",
        "Chapisha matokeo yaliyoidhinishwa",
        "Simamia ada, malipo, na mawasiliano",
        "Tengeneza ripoti za kitaaluma za shule"
      ]
    },
    {
      id: "HEAD_TEACHER",
      titleEn: "Academic oversight & quality control",
      titleSw: "Usimamizi wa kitaaluma na ubora",
      pointsEn: [
        "Review teacher-submitted examination marks",
        "Approve results or return with correction notes",
        "Monitor attendance and academic trends",
        "Share academic announcements"
      ],
      pointsSw: [
        "Kagua alama zilizowasilishwa na walimu",
        "Idhinisha matokeo au rudisha kwa marekebisho",
        "Fuatilia mahudhurio na mwelekeo wa kitaaluma",
        "Shiriki matangazo ya kitaaluma"
      ]
    },
    {
      id: "TEACHER",
      titleEn: "Classroom productivity workspace",
      titleSw: "Eneo la kazi la darasa",
      pointsEn: [
        "Mark daily student attendance",
        "Enter and submit examination marks",
        "View assigned classes, subjects, and timetable",
        "Track student results for your subjects"
      ],
      pointsSw: [
        "Weka mahudhurio ya kila siku",
        "Ingiza na wasilisha alama za mitihani",
        "Angalia madarasa, masomo, na ratiba",
        "Fuatilia matokeo ya wanafunzi kwa masomo yako"
      ]
    },
    {
      id: "ACCOUNTANT",
      titleEn: "Transparent TSh fee operations",
      titleSw: "Uendeshaji wa ada za TSh wenye uwazi",
      pointsEn: [
        "Maintain fee structures for the school",
        "Record payments and update balances instantly",
        "Review payment history and outstanding fees",
        "Produce fee statements and financial reports"
      ],
      pointsSw: [
        "Dumisha miundo ya ada ya shule",
        "Rekodi malipo na sasisha madeni papo hapo",
        "Kagua historia ya malipo na deni",
        "Tengeneza taarifa za ada na ripoti za fedha"
      ]
    },
    {
      id: "STUDENT",
      titleEn: "Personal academic companion",
      titleSw: "Mwenzako wa kitaaluma wa kibinafsi",
      pointsEn: [
        "View personal timetable and profile",
        "Track attendance history",
        "See only published examination results",
        "Check fee balance and announcements"
      ],
      pointsSw: [
        "Angalia ratiba na wasifu wako",
        "Fuatilia historia ya mahudhurio",
        "Ona matokeo yaliyochapishwa tu",
        "Angalia salio la ada na matangazo"
      ]
    },
    {
      id: "PARENT",
      titleEn: "Guardian transparency portal",
      titleSw: "Portal ya uwazi kwa mlezi",
      pointsEn: [
        "Follow linked children’s profiles",
        "View child attendance and published results",
        "Monitor fee balances and statements",
        "Receive school announcements"
      ],
      pointsSw: [
        "Fuatilia wasifu wa watoto waliohusishwa",
        "Angalia mahudhurio na matokeo yaliyochapishwa",
        "Fuatilia madeni na taarifa za ada",
        "Pokea matangazo ya shule"
      ]
    }
  ];

  let typeTimer = null;
  let activeRole = "SCHOOL_ADMIN";
  let countersDone = false;

  function lang() {
    return (window.SMRS_STORE && window.SMRS_STORE.getPrefs().lang) || "en";
  }

  function lt(key) {
    const pack = LP_I18N[lang()] || LP_I18N.en;
    return pack[key] || LP_I18N.en[key] || key;
  }

  function applyLandingI18n() {
    document.querySelectorAll("[data-i18n]").forEach((el) => {
      const key = el.getAttribute("data-i18n");
      const val = lt(key);
      if (val) el.textContent = val;
    });
    const y = $("lpYear");
    if (y) y.textContent = String(new Date().getFullYear());
    renderRoleTabs();
    showRole(activeRole);
    restartTypewriter();
  }

  function typePhrases() {
    return [lt("tw1"), lt("tw2"), lt("tw3"), lt("tw4"), lt("tw5")];
  }

  function restartTypewriter() {
    const el = $("lpTypewriter");
    if (!el) return;
    if (typeTimer) clearTimeout(typeTimer);
    const phrases = typePhrases();
    let pi = 0;
    let ci = 0;
    let deleting = false;

    function tick() {
      const full = phrases[pi];
      if (!deleting) {
        ci += 1;
        el.textContent = full.slice(0, ci);
        if (ci >= full.length) {
          deleting = true;
          typeTimer = setTimeout(tick, 1600);
          return;
        }
        typeTimer = setTimeout(tick, 55);
      } else {
        ci -= 1;
        el.textContent = full.slice(0, ci);
        if (ci <= 0) {
          deleting = false;
          pi = (pi + 1) % phrases.length;
          typeTimer = setTimeout(tick, 320);
          return;
        }
        typeTimer = setTimeout(tick, 28);
      }
    }
    el.textContent = "";
    tick();
  }

  function formatCount(n, format) {
    if (format === "compact") {
      if (n >= 1000000) return (n / 1000000).toFixed(1).replace(/\.0$/, "") + "M";
      if (n >= 1000) return Math.round(n / 1000) + "K";
    }
    return Math.round(n).toLocaleString(lang() === "sw" ? "sw-TZ" : "en-TZ");
  }

  function animateCounters() {
    if (countersDone) return;
    const nodes = document.querySelectorAll(".lp-stat");
    if (!nodes.length) return;
    countersDone = true;
    nodes.forEach((node) => {
      const target = parseFloat(node.dataset.count || "0");
      const suffix = node.dataset.suffix || "";
      const decimals = parseInt(node.dataset.decimals || "0", 10);
      const format = node.dataset.format || "";
      const label = node.querySelector(".lp-count");
      const start = performance.now();
      const dur = 1400;
      function frame(now) {
        const p = Math.min(1, (now - start) / dur);
        const eased = 1 - Math.pow(1 - p, 3);
        const val = target * eased;
        if (decimals > 0) label.textContent = val.toFixed(decimals) + suffix;
        else label.textContent = formatCount(val, format) + suffix;
        if (p < 1) requestAnimationFrame(frame);
      }
      requestAnimationFrame(frame);
    });
  }

  function setupCounterObserver() {
    const bar = document.querySelector(".lp-stats-bar");
    if (!bar || !("IntersectionObserver" in window)) {
      animateCounters();
      return;
    }
    const io = new IntersectionObserver(
      (entries) => {
        entries.forEach((e) => {
          if (e.isIntersecting) {
            animateCounters();
            io.disconnect();
          }
        });
      },
      { threshold: 0.35 }
    );
    io.observe(bar);
  }

  function renderRoleTabs() {
    const host = $("lpRoleTabs");
    if (!host) return;
    const Auth = window.SMRS_AUTH;
    host.innerHTML = ROLES.map((r) => {
      const label = Auth ? Auth.roleLabel(r.id, lang()) : r.id;
      return `<button type="button" class="lp-role-tab ${r.id === activeRole ? "active" : ""}" data-role="${r.id}" role="tab">${label}</button>`;
    }).join("");
  }

  function showRole(roleId) {
    activeRole = roleId;
    const role = ROLES.find((r) => r.id === roleId) || ROLES[1];
    const Auth = window.SMRS_AUTH;
    const name = Auth ? Auth.roleLabel(role.id, lang()) : role.id;
    $("lpRoleBadge").textContent = name;
    $("lpRoleTitle").textContent = lang() === "sw" ? role.titleSw : role.titleEn;
    $("lpRoleDesc").textContent =
      Auth && Auth.roleDesc ? Auth.roleDesc(role.id, lang()) : "";
    const points = lang() === "sw" ? role.pointsSw : role.pointsEn;
    $("lpRoleList").innerHTML = points.map((p) => `<li>${p}</li>`).join("");
    $("lpTryRole").textContent = `${lt("lpTryDemo")} ${name}`;
    $("lpTryRole").dataset.role = role.id;
    document.querySelectorAll(".lp-role-tab").forEach((btn) => {
      btn.classList.toggle("active", btn.dataset.role === role.id);
    });
  }

  function goAuth(opts) {
    if (typeof window.SMRS_showAuth === "function") {
      window.SMRS_showAuth(opts || {});
    }
  }

  function tryRole(roleId) {
    if (typeof window.SMRS_demoLogin === "function") {
      window.SMRS_demoLogin(roleId);
    }
  }

  function bind() {
    const scrollTo = (id) => {
      const el = document.getElementById(id);
      if (el) el.scrollIntoView({ behavior: "smooth", block: "start" });
    };
    document.querySelectorAll("[data-lp-scroll]").forEach((a) => {
      a.addEventListener("click", (e) => {
        e.preventDefault();
        scrollTo(a.getAttribute("data-lp-scroll"));
      });
    });

    const openAuth = () => goAuth({});
    const openRegister = () => goAuth({ tab: "register" });

    ["lpBtnSignIn", "lpBtnAccess", "lpBtnPortalCta", "lpFooterSignIn"].forEach((id) => {
      const el = $(id);
      if (el) el.addEventListener("click", openAuth);
    });
    ["lpBtnRegisterNav", "lpBtnRegisterHero", "lpBtnRegisterCta", "lpFooterRegister"].forEach((id) => {
      const el = $(id);
      if (el) el.addEventListener("click", openRegister);
    });

    const tabs = $("lpRoleTabs");
    if (tabs) {
      tabs.addEventListener("click", (e) => {
        const btn = e.target.closest("[data-role]");
        if (btn) showRole(btn.dataset.role);
      });
    }
    const tryBtn = $("lpTryRole");
    if (tryBtn) {
      tryBtn.addEventListener("click", () => tryRole(tryBtn.dataset.role || activeRole));
    }

    const menu = $("lpMenuToggle");
    if (menu) {
      menu.addEventListener("click", () => {
        const links = $("lpLinks");
        if (!links) return;
        const open = links.style.display === "flex";
        links.style.display = open ? "none" : "flex";
        links.style.flexDirection = "column";
        links.style.position = "absolute";
        links.style.top = "64px";
        links.style.left = "12px";
        links.style.right = "12px";
        links.style.background = "var(--surface-strong)";
        links.style.padding = "12px";
        links.style.borderRadius = "14px";
        links.style.border = "1px solid var(--glass-border)";
        links.style.zIndex = "60";
      });
    }
  }

  function showLanding() {
    const lv = $("landingView");
    const av = $("authView");
    const ap = $("appView");
    if (lv) lv.classList.remove("hidden");
    if (av) av.classList.add("hidden");
    if (ap) ap.classList.remove("active");
    countersDone = false;
    applyLandingI18n();
    setupCounterObserver();
    window.scrollTo({ top: 0, behavior: "instant" in window ? "instant" : "auto" });
  }

  function hideLanding() {
    const lv = $("landingView");
    if (lv) lv.classList.add("hidden");
  }

  window.SMRS_LANDING = {
    show: showLanding,
    hide: hideLanding,
    applyI18n: applyLandingI18n,
    lt
  };

  document.addEventListener("DOMContentLoaded", () => {
    // Landing binds after store/auth exist; app.js will call show/hide
    bind();
  });
})();
