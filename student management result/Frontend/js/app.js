/* SMRS App — UI renderer, i18n, shell, pages */
(function () {
  const $ = (id) => document.getElementById(id);
  const D = () => window.SMRS_DATA;
  const Auth = () => window.SMRS_AUTH;
  const W = () => window.SMRS_WORKFLOWS;
  const Store = () => window.SMRS_STORE;

  let currentPage = "Dashboard";
  let currentLang = "en";
  let currentTheme = "light";

  const I18N = {
    en: {
      signIn: "Sign in",
      registerSchool: "Register school",
      email: "Email address",
      password: "Password",
      continueDemo: "Continue with demo role",
      quickRoles: "Quick role demo",
      welcomeBack: "Welcome back",
      authLead: "Access your institutional workspace with role-based security.",
      brandTitle: "Modern school operations, refined.",
      brandLead: "A unified platform for academic records, attendance, examinations, and fees — designed for Tanzanian schools.",
      feat1t: "Role-based workspaces",
      feat1d: "Seven distinct portals with precise permissions.",
      feat2t: "Results pipeline",
      feat2d: "Teacher → Head Teacher → Publish → Student/Parent.",
      feat3t: "Fees in TSh",
      feat3d: "Record payments and track balances instantly.",
      schoolName: "School name",
      schoolType: "School type",
      region: "Region",
      district: "District",
      contactPerson: "Contact person",
      phone: "Phone",
      submitRegistration: "Submit registration",
      dashboard: "Dashboard",
      search: "Search this page...",
      previewRole: "Preview role",
      signOut: "Sign out",
      accessDenied: "Access denied",
      accessDeniedLead: "Your role does not have permission to view this page.",
      notifications: "Notifications",
      theme: "Theme",
      language: "Language",
      save: "Save",
      cancel: "Cancel",
      approve: "Approve",
      reject: "Reject",
      publish: "Publish",
      returnForCorrection: "Return for correction",
      recordPayment: "Record payment",
      enterMarks: "Enter marks",
      create: "Create",
      noData: "No records to display.",
      pending: "Pending",
      active: "Active",
      published: "Published",
      submitted: "Submitted",
      approved: "Approved",
      returned: "Returned",
      present: "Present",
      absent: "Absent",
      late: "Late",
      students: "Students",
      teachers: "Teachers",
      schools: "Schools",
      results: "Results",
      fees: "Fees",
      attendance: "Attendance",
      announcements: "Announcements",
      workspace: "Workspace",
      todayOverview: "Here is what is happening today.",
      schoolOverview: "School overview",
      systemOverview: "System overview",
      currency: "TSh",
      dark: "Dark",
      light: "Light",
      addStudent: "Add student",
      addTeacher: "Add teacher",
      addAnnouncement: "New announcement",
      resetDemo: "Reset demo data",
      exportCsv: "Export CSV",
      actions: "Actions",
      status: "Status",
      name: "Name",
      class: "Class",
      subject: "Subject",
      marks: "Marks",
      grade: "Grade",
      amount: "Amount",
      balance: "Balance",
      paid: "Paid",
      date: "Date",
      type: "Type",
      method: "Method",
      note: "Note",
      total: "Total",
      printReceipt: "Print receipt",
      correctionNote: "Correction note",
      audience: "Audience",
      message: "Message",
      title: "Title",
      academicYear: "Academic year",
      page_Dashboard: "Dashboard",
      page_School_Registrations: "School Registrations",
      page_All_Schools: "All Schools",
      page_System_Users: "System Users",
      page_System_Reports: "System Reports",
      page_System_Settings: "System Settings",
      page_Students: "Students",
      page_Teachers: "Teachers",
      page_Classes_Subjects: "Classes & Subjects",
      page_Attendance: "Attendance",
      page_Examinations: "Examinations",
      page_Results: "Results",
      page_Fees_Payments: "Fees & Payments",
      page_Parents_Guardians: "Parents & Guardians",
      page_Communication: "Communication",
      page_Reports: "Reports",
      page_Settings: "Settings",
      page_Review_Results: "Review Results",
      page_Published_Results: "Published Results",
      page_Attendance_Overview: "Attendance Overview",
      page_Academic_Reports: "Academic Reports",
      page_Announcements: "Announcements",
      page_My_Profile: "My Profile",
      page_My_Classes: "My Classes",
      page_My_Subjects: "My Subjects",
      page_Student_Attendance: "Student Attendance",
      page_Enter_Marks: "Enter Marks",
      page_My_Examinations: "My Examinations",
      page_Student_Results: "Student Results",
      page_Timetable: "Timetable",
      page_Fee_Structures: "Fee Structures",
      page_Record_Payments: "Record Payments",
      page_Payment_History: "Payment History",
      page_Student_Fee_Balances: "Student Fee Balances",
      page_Fee_Statements: "Fee Statements",
      page_Financial_Reports: "Financial Reports",
      page_My_Timetable: "My Timetable",
      page_My_Attendance: "My Attendance",
      page_My_Results: "My Results",
      page_Fee_Balance: "Fee Balance",
      page_My_Children: "My Children",
      page_Child_Attendance: "Child Attendance",
      page_Child_Results: "Child Results",
      page_Fee_Balances: "Fee Balances",
      page_Payments_Statements: "Payments / Statements"
    },
    sw: {
      signIn: "Ingia",
      registerSchool: "Sajili shule",
      email: "Barua pepe",
      password: "Nenosiri",
      continueDemo: "Endelea na jukumu la onyesho",
      quickRoles: "Onyesho la haraka la jukumu",
      welcomeBack: "Karibu tena",
      authLead: "Fikia eneo lako la kazi la taasisi kwa usalama wa majukumu.",
      brandTitle: "Uendeshaji wa kisasa wa shule, ulioboreshwa.",
      brandLead: "Jukwaa moja kwa rekodi za kitaaluma, mahudhurio, mitihani, na ada — lililoundwa kwa shule za Tanzania.",
      feat1t: "Maeneo ya kazi kwa majukumu",
      feat1d: "Milango saba tofauti yenye ruhusa sahihi.",
      feat2t: "Mtiririko wa matokeo",
      feat2d: "Mwalimu → Mwalimu Mkuu → Chapisha → Mwanafunzi/Mzazi.",
      feat3t: "Ada kwa TSh",
      feat3d: "Rekodi malipo na fuatilia madeni papo hapo.",
      schoolName: "Jina la shule",
      schoolType: "Aina ya shule",
      region: "Mkoa",
      district: "Wilaya",
      contactPerson: "Mtu wa mawasiliano",
      phone: "Simu",
      submitRegistration: "Wasilisha usajili",
      dashboard: "Dashibodi",
      search: "Tafuta kwenye ukurasa huu...",
      previewRole: "Hakiki jukumu",
      signOut: "Toka",
      accessDenied: "Ufikiaji umekataliwa",
      accessDeniedLead: "Jukumu lako halina ruhusa ya kuona ukurasa huu.",
      notifications: "Arifa",
      theme: "Mandhari",
      language: "Lugha",
      save: "Hifadhi",
      cancel: "Ghairi",
      approve: "Idhinisha",
      reject: "Kataa",
      publish: "Chapisha",
      returnForCorrection: "Rudisha kwa marekebisho",
      recordPayment: "Rekodi malipo",
      enterMarks: "Ingiza alama",
      create: "Unda",
      noData: "Hakuna rekodi za kuonyesha.",
      pending: "Inasubiri",
      active: "Hai",
      published: "Imechapishwa",
      submitted: "Imewasilishwa",
      approved: "Imeidhinishwa",
      returned: "Imerudishwa",
      present: "Yupo",
      absent: "Hayupo",
      late: "Amechelewa",
      students: "Wanafunzi",
      teachers: "Walimu",
      schools: "Shule",
      results: "Matokeo",
      fees: "Ada",
      attendance: "Mahudhurio",
      announcements: "Matangazo",
      workspace: "Eneo la kazi",
      todayOverview: "Hivi ndivyo vinavyoendelea leo.",
      schoolOverview: "Muhtasari wa shule",
      systemOverview: "Muhtasari wa mfumo",
      currency: "TSh",
      dark: "Giza",
      light: "Mwanga",
      addStudent: "Ongeza mwanafunzi",
      addTeacher: "Ongeza mwalimu",
      addAnnouncement: "Tangazo jipya",
      resetDemo: "Weka upya data ya onyesho",
      exportCsv: "Hamisha CSV",
      actions: "Vitendo",
      status: "Hali",
      name: "Jina",
      class: "Darasa",
      subject: "Somo",
      marks: "Alama",
      grade: "Daraja",
      amount: "Kiasi",
      balance: "Salio",
      paid: "Imelipwa",
      date: "Tarehe",
      type: "Aina",
      method: "Njia",
      note: "Maelezo",
      total: "Jumla",
      printReceipt: "Chapisha risiti",
      correctionNote: "Maelezo ya marekebisho",
      audience: "Hadhirima",
      message: "Ujumbe",
      title: "Kichwa",
      academicYear: "Mwaka wa masomo",
      page_Dashboard: "Dashibodi",
      page_School_Registrations: "Usajili wa Shule",
      page_All_Schools: "Shule Zote",
      page_System_Users: "Watumiaji wa Mfumo",
      page_System_Reports: "Ripoti za Mfumo",
      page_System_Settings: "Mipangilio ya Mfumo",
      page_Students: "Wanafunzi",
      page_Teachers: "Walimu",
      page_Classes_Subjects: "Madarasa na Masomo",
      page_Attendance: "Mahudhurio",
      page_Examinations: "Mitihani",
      page_Results: "Matokeo",
      page_Fees_Payments: "Ada na Malipo",
      page_Parents_Guardians: "Wazazi na Walezi",
      page_Communication: "Mawasiliano",
      page_Reports: "Ripoti",
      page_Settings: "Mipangilio",
      page_Review_Results: "Kagua Matokeo",
      page_Published_Results: "Matokeo Yaliyochapishwa",
      page_Attendance_Overview: "Muhtasari wa Mahudhurio",
      page_Academic_Reports: "Ripoti za Kitaaluma",
      page_Announcements: "Matangazo",
      page_My_Profile: "Wasifu Wangu",
      page_My_Classes: "Madarasa Yangu",
      page_My_Subjects: "Masomo Yangu",
      page_Student_Attendance: "Mahudhurio ya Wanafunzi",
      page_Enter_Marks: "Ingiza Alama",
      page_My_Examinations: "Mitihani Yangu",
      page_Student_Results: "Matokeo ya Wanafunzi",
      page_Timetable: "Ratiba",
      page_Fee_Structures: "Muundo wa Ada",
      page_Record_Payments: "Rekodi Malipo",
      page_Payment_History: "Historia ya Malipo",
      page_Student_Fee_Balances: "Madeni ya Wanafunzi",
      page_Fee_Statements: "Taarifa za Ada",
      page_Financial_Reports: "Ripoti za Fedha",
      page_My_Timetable: "Ratiba Yangu",
      page_My_Attendance: "Mahudhurio Yangu",
      page_My_Results: "Matokeo Yangu",
      page_Fee_Balance: "Salio la Ada",
      page_My_Children: "Watoto Wangu",
      page_Child_Attendance: "Mahudhurio ya Mtoto",
      page_Child_Results: "Matokeo ya Mtoto",
      page_Fee_Balances: "Madeni ya Ada",
      page_Payments_Statements: "Malipo / Taarifa"
    }
  };

  const ICONS = {
    Dashboard: "▣",
    "School Registrations": "☰",
    "All Schools": "⌂",
    "System Users": "☺",
    "System Reports": "▥",
    "System Settings": "⚙",
    Students: "🎓",
    Teachers: "👨‍🏫",
    "Classes & Subjects": "📚",
    Attendance: "✓",
    Examinations: "📝",
    Results: "★",
    "Fees & Payments": "₵",
    "Parents & Guardians": "👪",
    Communication: "✉",
    Reports: "▥",
    Settings: "⚙",
    "Review Results": "🔍",
    "Published Results": "📢",
    "Attendance Overview": "✓",
    "Academic Reports": "▥",
    Announcements: "📢",
    "My Profile": "☺",
    "My Classes": "📚",
    "My Subjects": "📖",
    "Student Attendance": "✓",
    "Enter Marks": "✎",
    "My Examinations": "📝",
    "Student Results": "★",
    Timetable: "◷",
    "Fee Structures": "₵",
    "Record Payments": "＋",
    "Payment History": "☰",
    "Student Fee Balances": "₵",
    "Fee Statements": "☰",
    "Financial Reports": "▥",
    "My Timetable": "◷",
    "My Attendance": "✓",
    "My Results": "★",
    "Fee Balance": "₵",
    "My Children": "👪",
    "Child Attendance": "✓",
    "Child Results": "★",
    "Fee Balances": "₵",
    "Payments / Statements": "☰"
  };

  function t(key) {
    return (I18N[currentLang] && I18N[currentLang][key]) || I18N.en[key] || key;
  }

  function pageLabel(page) {
    const key = "page_" + String(page).replace(/\s+/g, "_").replace(/&/g, "").replace(/\//g, "_").replace(/_+/g, "_");
    return t(key) !== key ? t(key) : page;
  }

  function esc(str) {
    return String(str ?? "")
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;");
  }

  function fmtMoney(n) {
    return `${t("currency")} ${Number(n || 0).toLocaleString("en-TZ")}`;
  }

  function statusBadge(status) {
    const map = {
      PENDING: "badge-warning",
      ACTIVE: "badge-success",
      PUBLISHED: "badge-success",
      SUBMITTED: "badge-info",
      APPROVED: "badge-success",
      RETURNED: "badge-danger",
      COMPLETED: "badge-neutral",
      UPCOMING: "badge-info",
      PRESENT: "badge-success",
      ABSENT: "badge-danger",
      LATE: "badge-warning",
      PAID: "badge-success",
      PARTIAL: "badge-warning",
      UNPAID: "badge-danger",
      REJECTED: "badge-danger"
    };
    const label = {
      PENDING: t("pending"),
      ACTIVE: t("active"),
      PUBLISHED: t("published"),
      SUBMITTED: t("submitted"),
      APPROVED: t("approved"),
      RETURNED: t("returned"),
      PRESENT: t("present"),
      ABSENT: t("absent"),
      LATE: t("late")
    }[status] || status;
    return `<span class="badge ${map[status] || "badge-neutral"}">${esc(label)}</span>`;
  }

  function toast(message, type = "success") {
    const el = document.createElement("div");
    el.className = `toast ${type}`;
    el.innerHTML = `<div>${esc(message)}</div>`;
    $("toastContainer").appendChild(el);
    setTimeout(() => {
      el.style.opacity = "0";
      setTimeout(() => el.remove(), 220);
    }, 3200);
  }

  function applyPrefs() {
    const prefs = Store().getPrefs();
    currentLang = prefs.lang || "en";
    currentTheme = prefs.theme || "light";
    document.documentElement.setAttribute("data-theme", currentTheme);
    document.documentElement.setAttribute("lang", currentLang);
    document.querySelectorAll("[data-lang-btn]").forEach((b) => {
      b.classList.toggle("active", b.dataset.langBtn === currentLang);
    });
    document.querySelectorAll("[data-theme-btn]").forEach((b) => {
      b.classList.toggle("active", b.dataset.themeBtn === currentTheme);
    });
  }

  function setLang(lang) {
    currentLang = lang;
    Store().setPrefs({ lang });
    applyPrefs();
    renderAuthStatic();
    if (window.SMRS_LANDING) window.SMRS_LANDING.applyI18n();
    if (Auth().isAuthenticated()) {
      renderShell();
      renderPage();
    }
  }

  function setTheme(theme) {
    currentTheme = theme;
    Store().setPrefs({ theme });
    applyPrefs();
  }

  /* ---------- Auth UI ---------- */
  function renderAuthStatic() {
    const brandTitle = $("authBrandTitle");
    if (!brandTitle) return;
    brandTitle.textContent = t("brandTitle");
    $("authBrandLead").textContent = t("brandLead");
    $("feat1t").textContent = t("feat1t");
    $("feat1d").textContent = t("feat1d");
    $("feat2t").textContent = t("feat2t");
    $("feat2d").textContent = t("feat2d");
    $("feat3t").textContent = t("feat3t");
    $("feat3d").textContent = t("feat3d");
    $("authWelcome").textContent = t("welcomeBack");
    $("authLead").textContent = t("authLead");
    $("tabSignIn").textContent = t("signIn");
    $("tabRegister").textContent = t("registerSchool");
    $("labelEmail").textContent = t("email");
    $("labelPassword").textContent = t("password");
    $("btnSignIn").textContent = t("signIn");
    $("quickRolesLabel").textContent = t("quickRoles");
    $("btnSubmitReg").textContent = t("submitRegistration");
    const backHome = $("authBackHome");
    if (backHome && window.SMRS_LANDING) {
      const label = window.SMRS_LANDING.lt("lpBackHome");
      const span = backHome.querySelector("span");
      if (span) span.textContent = label;
      else backHome.textContent = "← " + label;
    }

    // Role chips
    const grid = $("roleGrid");
    grid.innerHTML = Object.keys(Auth().ROLE_PAGES)
      .map((role) => {
        return `<button type="button" class="role-chip" data-demo-role="${role}">
          ${esc(Auth().roleLabel(role, currentLang))}
          <small>${esc(Auth().roleDesc(role, currentLang))}</small>
        </button>`;
      })
      .join("");
  }

  function showLanding() {
    if (window.SMRS_LANDING) window.SMRS_LANDING.show();
    else {
      $("authView").classList.add("hidden");
      $("appView").classList.remove("active");
    }
  }

  function showAuth(opts) {
    opts = opts || {};
    if (window.SMRS_LANDING) window.SMRS_LANDING.hide();
    $("authView").classList.remove("hidden");
    $("appView").classList.remove("active");
    renderAuthStatic();
    // Optional: open register tab
    if (opts.tab === "register") {
      const tabReg = $("tabRegister");
      const tabSign = $("tabSignIn");
      const paneReg = $("registerPanel");
      const paneSign = $("signInPanel");
      if (tabReg && tabSign) {
        tabReg.classList.add("active");
        tabSign.classList.remove("active");
      }
      if (paneReg && paneSign) {
        paneReg.classList.remove("hidden");
        paneSign.classList.add("hidden");
      }
    } else {
      const tabReg = $("tabRegister");
      const tabSign = $("tabSignIn");
      const paneReg = $("registerPanel");
      const paneSign = $("signInPanel");
      if (tabReg && tabSign) {
        tabSign.classList.add("active");
        tabReg.classList.remove("active");
      }
      if (paneReg && paneSign) {
        paneSign.classList.remove("hidden");
        paneReg.classList.add("hidden");
      }
    }
    window.scrollTo({ top: 0, behavior: "auto" });
  }

  function showApp() {
    if (window.SMRS_LANDING) window.SMRS_LANDING.hide();
    $("authView").classList.add("hidden");
    $("appView").classList.add("active");
    renderShell();
    renderPage();
  }

  // Bridges for landing.js
  window.SMRS_showAuth = showAuth;
  window.SMRS_demoLogin = function (role) {
    try {
      Auth().loginWithRole(role);
      showApp();
    } catch (e) {
      toast(e.message || "Login failed", "error");
    }
  };

  /* ---------- Shell ---------- */
  function session() {
    return Auth().getSession();
  }

  function renderShell() {
    const s = session();
    if (!s) return showAuth();
    $("sidebarRole").textContent = Auth().roleLabel(s.role, currentLang);
    $("sidebarUserName").textContent = s.name;
    $("sidebarUserEmail").textContent = s.email;
    $("sidebarUserAvatar").textContent = s.avatar;
    if (s.role === "SUPER_ADMIN") {
      $("sidebarSchoolName").textContent = currentLang === "sw" ? "Shule zote zilizosajiliwa" : "All registered schools";
      $("sidebarSchoolLocation").textContent = currentLang === "sw" ? "Usimamizi wa mfumo mzima" : "System-wide administration";
    } else {
      $("sidebarSchoolName").textContent = "Mwanga Secondary School";
      $("sidebarSchoolLocation").textContent = "Mbeya, Tanzania";
    }
    $("globalSearch").placeholder = t("search");
    $("previewRoleLabel").textContent = t("previewRole");
    $("logoutBtnLabel").textContent = t("signOut");
    $("breadcrumbWorkspace").textContent = t("workspace");
    $("currentDate").textContent = new Date().toLocaleDateString(currentLang === "sw" ? "sw-TZ" : "en-GB", {
      weekday: "short",
      year: "numeric",
      month: "short",
      day: "numeric"
    });

    // Role switcher
    const sel = $("roleSwitcher");
    sel.innerHTML = Object.keys(Auth().ROLE_PAGES)
      .map((r) => `<option value="${r}" ${r === s.role ? "selected" : ""}>${esc(Auth().roleLabel(r, currentLang))}</option>`)
      .join("");

    renderNavigation();
  }

  function renderNavigation() {
    const s = session();
    const pages = Auth().pagesFor(s.role);
    if (!pages.includes(currentPage)) currentPage = pages[0] || "Dashboard";
    const pending = D().schoolRegistrations.filter((x) => x.status === "PENDING").length;
    $("sidebarNav").innerHTML = pages
      .map((p) => {
        const count =
          p === "School Registrations" && pending
            ? `<span class="nav-count">${pending}</span>`
            : p === "Review Results" && D().results.filter((r) => r.status === "SUBMITTED").length
              ? `<span class="nav-count">${D().results.filter((r) => r.status === "SUBMITTED").length}</span>`
              : "";
        return `<button class="nav-item ${p === currentPage ? "active" : ""}" data-page="${esc(p)}">
          <span class="nav-icon">${ICONS[p] || "•"}</span>
          <span class="nav-label">${esc(pageLabel(p))}</span>${count}
        </button>`;
      })
      .join("");
  }

  /* ---------- Page router ---------- */
  function renderPage() {
    const s = session();
    if (!s) return showAuth();
    if (!Auth().canAccessPage(currentPage, s.role)) {
      $("pageKicker").textContent = "403";
      $("pageTitle").textContent = t("accessDenied");
      $("pageSubtitle").textContent = t("accessDeniedLead");
      $("contentArea").innerHTML = `<div class="denied-state"><h3>403</h3><p class="muted">${esc(t("accessDeniedLead"))}</p></div>`;
      return;
    }
    $("breadcrumbTitle").textContent = pageLabel(currentPage);
    $("pageTitle").textContent = pageLabel(currentPage);
    const kicker = s.role === "SUPER_ADMIN" ? t("systemOverview") : t("schoolOverview");
    $("pageKicker").textContent = kicker.toUpperCase();
    $("pageSubtitle").textContent = t("todayOverview");

    const renderers = {
      Dashboard: renderDashboard,
      "School Registrations": renderSchoolRegistrations,
      "All Schools": renderAllSchools,
      "System Users": renderSystemUsers,
      "System Reports": renderGenericReport,
      "System Settings": renderSettings,
      Students: renderStudents,
      Teachers: renderTeachers,
      "Classes & Subjects": renderClassesSubjects,
      Attendance: renderAttendanceAdmin,
      Examinations: renderExaminations,
      Results: renderResultsAdmin,
      "Fees & Payments": renderFeesAdmin,
      "Parents & Guardians": renderParents,
      Communication: renderCommunication,
      Reports: renderGenericReport,
      Settings: renderSettings,
      "Review Results": renderReviewResults,
      "Published Results": renderPublishedResults,
      "Attendance Overview": renderAttendanceAdmin,
      "Academic Reports": renderGenericReport,
      Announcements: renderCommunication,
      "My Profile": renderMyProfile,
      "My Classes": renderMyClasses,
      "My Subjects": renderMySubjects,
      "Student Attendance": renderTeacherAttendance,
      "Enter Marks": renderEnterMarks,
      "My Examinations": renderExaminations,
      "Student Results": renderTeacherResults,
      Timetable: renderTimetable,
      "Fee Structures": renderFeeStructures,
      "Record Payments": renderRecordPayments,
      "Payment History": renderPaymentHistory,
      "Student Fee Balances": renderFeeBalances,
      "Fee Statements": renderFeeBalances,
      "Financial Reports": renderGenericReport,
      "My Timetable": renderTimetable,
      "My Attendance": renderMyAttendance,
      "My Results": renderMyResults,
      "Fee Balance": renderMyFeeBalance,
      "My Children": renderMyChildren,
      "Child Attendance": renderChildAttendance,
      "Child Results": renderChildResults,
      "Fee Balances": renderChildFees,
      "Payments / Statements": renderPaymentHistory
    };

    const fn = renderers[currentPage] || renderDashboard;
    $("contentArea").innerHTML = fn();
    bindPageEvents();
  }

  /* ---------- Helpers ---------- */
  function kpi(label, value, meta) {
    return `<div class="kpi-card"><div class="kpi-label">${esc(label)}</div><div class="kpi-value" data-count="${esc(value)}">${esc(value)}</div><div class="kpi-meta">${esc(meta || "")}</div></div>`;
  }

  function panel(title, body, actions = "") {
    return `<section class="panel"><div class="panel-header"><h3>${esc(title)}</h3><div class="panel-actions">${actions}</div></div>${body}</section>`;
  }

  function table(headers, rows) {
    if (!rows.length) return `<div class="empty-state"><p class="muted">${esc(t("noData"))}</p></div>`;
    return `<div class="table-wrap"><table><thead><tr>${headers.map((h) => `<th>${esc(h)}</th>`).join("")}</tr></thead><tbody>${rows.join("")}</tbody></table></div>`;
  }

  /* ---------- Dashboards ---------- */
  function renderDashboard() {
    const s = session();
    const role = s.role;
    if (role === "SUPER_ADMIN") {
      const pending = D().schoolRegistrations.filter((r) => r.status === "PENDING").length;
      return (
        `<div class="kpi-grid">
          ${kpi(t("schools"), D().schools.length, "Active institutions")}
          ${kpi(t("pending"), pending, "Registration requests")}
          ${kpi("Users", Object.keys(D().demoUsers).length, "Demo roles")}
          ${kpi("Version", D().config.version, "Frontend prototype")}
        </div>` +
        panel(
          "Pending school registrations",
          table(
            ["School", "Type", "Region", "Submitted", "Status", "Actions"],
            D().schoolRegistrations
              .filter((r) => r.status === "PENDING")
              .map(
                (r) => `<tr>
              <td><strong>${esc(r.schoolName)}</strong><div class="soft">${esc(r.contactPerson)}</div></td>
              <td>${esc(r.schoolType)}</td><td>${esc(r.region)}</td><td>${esc(r.submittedDate)}</td>
              <td>${statusBadge(r.status)}</td>
              <td class="table-actions">
                <button class="btn btn-success btn-sm" data-school-approve="${r.id}">${esc(t("approve"))}</button>
                <button class="btn btn-danger btn-sm" data-school-reject="${r.id}">${esc(t("reject"))}</button>
              </td></tr>`
              )
          )
        )
      );
    }

    if (role === "STUDENT") {
      const sid = s.studentId;
      const published = D().results.filter((r) => r.studentId === sid && r.status === "PUBLISHED");
      const fees = D().studentFees.filter((f) => f.studentId === sid);
      const bal = fees.reduce((a, f) => a + f.balance, 0);
      return (
        `<div class="kpi-grid">
          ${kpi(t("results"), published.length, "Published")}
          ${kpi(t("fees"), fmtMoney(bal), "Outstanding")}
          ${kpi(t("attendance"), D().attendance.filter((a) => a.studentId === sid).length, "Records")}
          ${kpi("Class", (W().getClass(W().getStudent(sid)?.classId) || {}).name || "—", "Current")}
        </div>` +
        panel(
          "Latest published results",
          table(
            ["Exam", "Subject", "Marks", "Grade"],
            published.slice(0, 6).map((r) => {
              const exam = D().examinations.find((e) => e.id === r.examinationId);
              const sub = W().getSubject(r.subjectId);
              return `<tr><td>${esc(exam?.name || r.examinationId)}</td><td>${esc(sub?.name || "")}</td><td>${r.marks}/${r.maxMarks}</td><td>${W().grade(r.marks, r.maxMarks)}</td></tr>`;
            })
          )
        )
      );
    }

    if (role === "PARENT") {
      const children = D().students.filter((st) => (D().parents.find((p) => p.id === s.parentId)?.children || []).includes(st.id));
      return (
        `<div class="kpi-grid">
          ${kpi("Children", children.length, "Linked")}
          ${kpi(t("results"), D().results.filter((r) => children.some((c) => c.id === r.studentId) && r.status === "PUBLISHED").length, "Published")}
          ${kpi(t("fees"), fmtMoney(D().studentFees.filter((f) => children.some((c) => c.id === f.studentId)).reduce((a, f) => a + f.balance, 0)), "Outstanding")}
          ${kpi(t("announcements"), D().announcements.length, "Active")}
        </div>` +
        panel(
          "My children",
          table(
            ["Name", "Admission", "Class", "Status"],
            children.map((c) => {
              const cls = W().getClass(c.classId);
              return `<tr><td><strong>${esc(c.firstName + " " + c.lastName)}</strong></td><td>${esc(c.admissionNo)}</td><td>${esc(cls?.name || "")}</td><td>${statusBadge(c.status)}</td></tr>`;
            })
          )
        )
      );
    }

    if (role === "TEACHER") {
      return (
        `<div class="kpi-grid">
          ${kpi("My classes", D().teachers.find((x) => x.id === "TCH001")?.classes.length || 0, "Assigned")}
          ${kpi(t("students"), D().students.length, "In school")}
          ${kpi("Submitted", D().results.filter((r) => r.status === "SUBMITTED" && r.teacherId === "TCH001").length, "Awaiting review")}
          ${kpi("Returned", D().results.filter((r) => r.status === "RETURNED" && r.teacherId === "TCH001").length, "Need correction")}
        </div>` +
        panel(
          "Quick actions",
          `<div class="quick-grid">
            <button class="quick-btn" data-quick="Enter Marks"><span>✎</span>${esc(t("enterMarks"))}</button>
            <button class="quick-btn" data-quick="Student Attendance"><span>✓</span>${esc(t("attendance"))}</button>
            <button class="quick-btn" data-quick="Student Results"><span>★</span>${esc(t("results"))}</button>
            <button class="quick-btn" data-quick="Timetable"><span>◷</span>Timetable</button>
          </div>`
        )
      );
    }

    if (role === "HEAD_TEACHER") {
      return (
        `<div class="kpi-grid">
          ${kpi("To review", D().results.filter((r) => r.status === "SUBMITTED").length, "Submitted marks")}
          ${kpi(t("approved"), D().results.filter((r) => r.status === "APPROVED").length, "Ready to publish")}
          ${kpi(t("teachers"), D().teachers.length, "Active")}
          ${kpi(t("students"), D().students.length, "Enrolled")}
        </div>` +
        panel(
          "Results awaiting review",
          table(
            ["Student", "Subject", "Marks", "Status", "Actions"],
            D().results
              .filter((r) => r.status === "SUBMITTED")
              .map(
                (r) => `<tr>
              <td>${esc(W().studentName(r.studentId))}</td>
              <td>${esc(W().getSubject(r.subjectId)?.name || "")}</td>
              <td>${r.marks}/${r.maxMarks}</td>
              <td>${statusBadge(r.status)}</td>
              <td><button class="btn btn-primary btn-sm" data-review="${r.id}">Review</button></td>
            </tr>`
              )
          )
        )
      );
    }

    if (role === "ACCOUNTANT") {
      const outstanding = D().studentFees.reduce((a, f) => a + f.balance, 0);
      const collected = D().payments.reduce((a, p) => a + p.amount, 0);
      return (
        `<div class="kpi-grid">
          ${kpi("Collected", fmtMoney(collected), "All payments")}
          ${kpi("Outstanding", fmtMoney(outstanding), "Balances")}
          ${kpi("Payments", D().payments.length, "Transactions")}
          ${kpi("Fee items", D().feeStructures.length, "Structures")}
        </div>` +
        panel(
          "Recent payments",
          table(
            ["Date", "Student", "Amount", "Method", "Reference"],
            D().payments.slice(0, 8).map(
              (p) => `<tr>
              <td>${esc(p.date)}</td>
              <td>${esc(W().studentName(p.studentId))}</td>
              <td>${fmtMoney(p.amount)}</td>
              <td>${esc(p.method)}</td>
              <td>${esc(p.reference)}</td>
            </tr>`
            )
          ),
          `<button class="btn btn-primary btn-sm" data-quick="Record Payments">${esc(t("recordPayment"))}</button>`
        )
      );
    }

    // SCHOOL_ADMIN default
    const outstanding = D().studentFees.reduce((a, f) => a + f.balance, 0);
    return (
      `<div class="kpi-grid">
        ${kpi(t("students"), D().students.length, "Active")}
        ${kpi(t("teachers"), D().teachers.length, "Staff")}
        ${kpi("To publish", D().results.filter((r) => r.status === "APPROVED").length, "Approved results")}
        ${kpi("Outstanding", fmtMoney(outstanding), "Fees")}
      </div>
      <div class="grid-2">
        ${panel(
          "Results pipeline",
          table(
            ["Status", "Count"],
            ["SUBMITTED", "APPROVED", "PUBLISHED", "RETURNED"].map((st) => {
              const n = D().results.filter((r) => r.status === st).length;
              return `<tr><td>${statusBadge(st)}</td><td><strong>${n}</strong></td></tr>`;
            })
          ),
          `<button class="btn btn-primary btn-sm" data-publish-all="${t("publish")}">${esc(t("publish"))}</button>`
        )}
        ${panel(
          t("announcements"),
          `<div style="display:grid;gap:10px">${D()
            .announcements.map(
              (a) => `<div class="glass" style="padding:12px;border-radius:12px">
              <strong>${esc(a.title)}</strong>
              <div class="soft" style="font-size:0.85rem;margin-top:4px">${esc(a.message)}</div>
              <div class="soft" style="font-size:0.75rem;margin-top:6px">${esc(a.date)}</div>
            </div>`
            )
            .join("")}</div>`,
          `<button class="btn btn-ghost btn-sm" data-open-modal="announce">${esc(t("create"))}</button>`
        )}
      </div>`
    );
  }

  /* ---------- Shared list pages ---------- */
  function renderSchoolRegistrations() {
    return panel(
      "School registration requests",
      table(
        ["School", "Type", "Region / District", "Contact", "Submitted", "Status", "Actions"],
        D().schoolRegistrations.map((r) => {
          const actions =
            r.status === "PENDING"
              ? `<button class="btn btn-success btn-sm" data-school-approve="${r.id}">${esc(t("approve"))}</button>
                 <button class="btn btn-danger btn-sm" data-school-reject="${r.id}">${esc(t("reject"))}</button>`
              : "—";
          return `<tr>
            <td><strong>${esc(r.schoolName)}</strong></td>
            <td>${esc(r.schoolType)}</td>
            <td>${esc(r.region)} / ${esc(r.district)}</td>
            <td>${esc(r.contactPerson)}<div class="soft">${esc(r.email)}</div></td>
            <td>${esc(r.submittedDate)}</td>
            <td>${statusBadge(r.status)}</td>
            <td class="table-actions">${actions}</td>
          </tr>`;
        })
      )
    );
  }

  function renderAllSchools() {
    return panel(
      "Registered schools",
      table(
        ["Name", "Code", "Type", "Region", "Students", "Teachers", "Status"],
        D().schools.map(
          (s) => `<tr>
          <td><strong>${esc(s.name)}</strong><div class="soft">${esc(s.email)}</div></td>
          <td>${esc(s.code)}</td><td>${esc(s.type)}</td><td>${esc(s.region)}</td>
          <td>${s.studentCount}</td><td>${s.teacherCount}</td><td>${statusBadge(s.status)}</td>
        </tr>`
        )
      )
    );
  }

  function renderSystemUsers() {
    return panel(
      "Demo system users",
      table(
        ["Name", "Email", "Role", "School"],
        Object.values(D().demoUsers).map(
          (u) => `<tr>
          <td><strong>${esc(u.name)}</strong></td>
          <td>${esc(u.email)}</td>
          <td>${esc(Auth().roleLabel(u.role, currentLang))}</td>
          <td>${esc(u.schoolId || "—")}</td>
        </tr>`
        )
      )
    );
  }

  function renderStudents() {
    return panel(
      t("students"),
      table(
        ["Name", "Admission", "Class", "Gender", "Status"],
        D().students.map((s) => {
          const cls = W().getClass(s.classId);
          return `<tr>
            <td><strong>${esc(s.firstName + " " + s.lastName)}</strong></td>
            <td>${esc(s.admissionNo)}</td>
            <td>${esc(cls?.name || "")}</td>
            <td>${esc(s.gender)}</td>
            <td>${statusBadge(s.status)}</td>
          </tr>`;
        })
      ),
      `<button class="btn btn-primary btn-sm" data-open-modal="student">${esc(t("create"))}</button>`
    );
  }

  function renderTeachers() {
    return panel(
      t("teachers"),
      table(
        ["Name", "Email", "Phone", "Subjects", "Status"],
        D().teachers.map(
          (tch) => `<tr>
          <td><strong>${esc(tch.name)}</strong></td>
          <td>${esc(tch.email)}</td>
          <td>${esc(tch.phone)}</td>
          <td>${esc(tch.subjects.map((id) => W().getSubject(id)?.code).filter(Boolean).join(", "))}</td>
          <td>${statusBadge(tch.status)}</td>
        </tr>`
        )
      )
    );
  }

  function renderClassesSubjects() {
    return `<div class="grid-2">
      ${panel(
        "Classes",
        table(
          ["Name", "Level", "Stream", "Capacity", "Class teacher"],
          D().classes.map((c) => {
            const tch = D().teachers.find((x) => x.id === c.classTeacherId);
            return `<tr><td><strong>${esc(c.name)}</strong></td><td>${esc(c.level)}</td><td>${esc(c.stream)}</td><td>${c.capacity}</td><td>${esc(tch?.name || "—")}</td></tr>`;
          })
        )
      )}
      ${panel(
        "Subjects",
        table(
          ["Name", "Code", "Category"],
          D().subjects.map((s) => `<tr><td><strong>${esc(s.name)}</strong></td><td>${esc(s.code)}</td><td>${esc(s.category)}</td></tr>`)
        )
      )}
    </div>`;
  }

  function renderAttendanceAdmin() {
    return panel(
      t("attendance"),
      table(
        ["Date", "Student", "Class", "Status", "Marked by"],
        D().attendance.map((a) => {
          const cls = W().getClass(a.classId);
          return `<tr>
            <td>${esc(a.date)}</td>
            <td>${esc(W().studentName(a.studentId))}</td>
            <td>${esc(cls?.name || "")}</td>
            <td>${statusBadge(a.status)}</td>
            <td>${esc(a.markedBy)}</td>
          </tr>`;
        })
      )
    );
  }

  function renderTeacherAttendance() {
    const today = new Date().toISOString().slice(0, 10);
    return panel(
      `Mark attendance — ${today}`,
      table(
        ["Student", "Class", "Status"],
        D().students.map((s) => {
          const existing = D().attendance.find((a) => a.studentId === s.id && a.date === today);
          const val = existing?.status || "PRESENT";
          return `<tr>
            <td><strong>${esc(s.firstName + " " + s.lastName)}</strong></td>
            <td>${esc(W().getClass(s.classId)?.name || "")}</td>
            <td>
              <select class="form-control" data-attendance="${s.id}" style="max-width:160px">
                ${["PRESENT", "ABSENT", "LATE"]
                  .map((st) => `<option value="${st}" ${st === val ? "selected" : ""}>${esc(st)}</option>`)
                  .join("")}
              </select>
            </td>
          </tr>`;
        })
      )
    );
  }

  function renderExaminations() {
    return panel(
      "Examinations",
      table(
        ["Name", "Type", "Dates", "Status"],
        D().examinations.map(
          (e) => `<tr>
          <td><strong>${esc(e.name)}</strong></td>
          <td>${esc(e.type)}</td>
          <td>${esc(e.startDate)} → ${esc(e.endDate)}</td>
          <td>${statusBadge(e.status)}</td>
        </tr>`
        )
      ),
      `<button class="btn btn-primary btn-sm" data-open-modal="exam">${esc(t("create"))}</button>`
    );
  }

  function renderResultsAdmin() {
    const approvedByExam = {};
    D().results.filter((r) => r.status === "APPROVED").forEach((r) => {
      approvedByExam[r.examinationId] = (approvedByExam[r.examinationId] || 0) + 1;
    });
    return (
      panel(
        "All results",
        table(
          ["Student", "Exam", "Subject", "Marks", "Status", "Actions"],
          D().results.map((r) => {
            const exam = D().examinations.find((e) => e.id === r.examinationId);
            const pubBtn =
              r.status === "APPROVED"
                ? `<button class="btn btn-primary btn-sm" data-publish-exam="${r.examinationId}">${esc(t("publish"))}</button>`
                : "—";
            return `<tr>
              <td>${esc(W().studentName(r.studentId))}</td>
              <td>${esc(exam?.name || "")}</td>
              <td>${esc(W().getSubject(r.subjectId)?.name || "")}</td>
              <td>${r.marks}/${r.maxMarks}</td>
              <td>${statusBadge(r.status)}</td>
              <td>${pubBtn}</td>
            </tr>`;
          })
        ),
        `<button class="btn btn-primary btn-sm" data-publish-all="1">${esc(t("publish"))} all approved</button>`
      )
    );
  }

  function renderReviewResults() {
    return panel(
      "Review submitted results",
      table(
        ["Student", "Subject", "Exam", "Marks", "Remarks", "Actions"],
        D().results
          .filter((r) => r.status === "SUBMITTED")
          .map((r) => {
            const exam = D().examinations.find((e) => e.id === r.examinationId);
            return `<tr>
              <td>${esc(W().studentName(r.studentId))}</td>
              <td>${esc(W().getSubject(r.subjectId)?.name || "")}</td>
              <td>${esc(exam?.name || "")}</td>
              <td>${r.marks}/${r.maxMarks}</td>
              <td>${esc(r.remarks || "")}</td>
              <td><button class="btn btn-primary btn-sm" data-review="${r.id}">Review</button></td>
            </tr>`;
          })
      )
    );
  }

  function renderPublishedResults() {
    return panel(
      "Published results",
      table(
        ["Student", "Subject", "Exam", "Marks", "Grade"],
        D().results
          .filter((r) => r.status === "PUBLISHED")
          .map((r) => {
            const exam = D().examinations.find((e) => e.id === r.examinationId);
            return `<tr>
              <td>${esc(W().studentName(r.studentId))}</td>
              <td>${esc(W().getSubject(r.subjectId)?.name || "")}</td>
              <td>${esc(exam?.name || "")}</td>
              <td>${r.marks}/${r.maxMarks}</td>
              <td>${W().grade(r.marks, r.maxMarks)}</td>
            </tr>`;
          })
      )
    );
  }

  function renderEnterMarks() {
    return panel(
      t("enterMarks"),
      `<form id="marksForm">
        <div class="form-row">
          <div class="form-group"><label class="form-label">Student</label>
            <select class="form-control" name="studentId" required>
              ${D().students.map((s) => `<option value="${s.id}">${esc(s.firstName + " " + s.lastName)}</option>`).join("")}
            </select>
          </div>
          <div class="form-group"><label class="form-label">Subject</label>
            <select class="form-control" name="subjectId" required>
              ${D().subjects.map((s) => `<option value="${s.id}">${esc(s.name)}</option>`).join("")}
            </select>
          </div>
        </div>
        <div class="form-row">
          <div class="form-group"><label class="form-label">Examination</label>
            <select class="form-control" name="examinationId" required>
              ${D().examinations.map((e) => `<option value="${e.id}">${esc(e.name)}</option>`).join("")}
            </select>
          </div>
          <div class="form-group"><label class="form-label">Marks</label>
            <input class="form-control" type="number" name="marks" min="0" max="100" required>
          </div>
        </div>
        <div class="form-group"><label class="form-label">Remarks</label>
          <input class="form-control" name="remarks" placeholder="Optional note">
        </div>
        <button class="btn btn-primary" type="submit">${esc(t("enterMarks"))}</button>
      </form>`
    );
  }

  function renderTeacherResults() {
    return panel(
      "My submitted results",
      table(
        ["Student", "Subject", "Marks", "Status", "Remarks"],
        D().results
          .filter((r) => r.teacherId === "TCH001")
          .map(
            (r) => `<tr>
            <td>${esc(W().studentName(r.studentId))}</td>
            <td>${esc(W().getSubject(r.subjectId)?.name || "")}</td>
            <td>${r.marks}/${r.maxMarks}</td>
            <td>${statusBadge(r.status)}</td>
            <td>${esc(r.remarks || "")}</td>
          </tr>`
          )
      )
    );
  }

  function renderFeesAdmin() {
    return (
      panel(
        "Student fee balances",
        table(
          ["Student", "Fee", "Amount", "Paid", "Balance", "Status"],
          D().studentFees.map((f) => {
            const fs = D().feeStructures.find((x) => x.id === f.feeStructureId);
            return `<tr>
              <td>${esc(W().studentName(f.studentId))}</td>
              <td>${esc(fs?.name || "")}</td>
              <td>${fmtMoney(f.amount)}</td>
              <td>${fmtMoney(f.paid)}</td>
              <td><strong>${fmtMoney(f.balance)}</strong></td>
              <td>${statusBadge(f.status)}</td>
            </tr>`;
          })
        ),
        `<button class="btn btn-primary btn-sm" data-quick="Record Payments">${esc(t("recordPayment"))}</button>`
      ) +
      panel(
        "Recent payments",
        table(
          ["Date", "Student", "Amount", "Method", "Reference"],
          D().payments.map(
            (p) => `<tr>
            <td>${esc(p.date)}</td>
            <td>${esc(W().studentName(p.studentId))}</td>
            <td>${fmtMoney(p.amount)}</td>
            <td>${esc(p.method)}</td>
            <td>${esc(p.reference)}</td>
          </tr>`
          )
        )
      )
    );
  }

  function renderFeeStructures() {
    return panel(
      "Fee structures",
      table(
        ["Name", "Amount", "Academic year"],
        D().feeStructures.map((f) => `<tr><td><strong>${esc(f.name)}</strong></td><td>${fmtMoney(f.amount)}</td><td>${esc(f.academicYear)}</td></tr>`)
      )
    );
  }

  function renderRecordPayments() {
    return panel(
      t("recordPayment"),
      `<form id="paymentForm">
        <div class="form-group"><label class="form-label">Student</label>
          <select class="form-control" name="studentId" required>
            ${D().students.map((s) => `<option value="${s.id}">${esc(s.firstName + " " + s.lastName)}</option>`).join("")}
          </select>
        </div>
        <div class="form-row">
          <div class="form-group"><label class="form-label">Amount (TSh)</label>
            <input class="form-control" type="number" name="amount" min="1" required>
          </div>
          <div class="form-group"><label class="form-label">Method</label>
            <select class="form-control" name="method">
              <option value="CASH">Cash</option>
              <option value="MOBILE_MONEY">Mobile Money</option>
              <option value="BANK">Bank</option>
            </select>
          </div>
        </div>
        <div class="form-group"><label class="form-label">Reference</label>
          <input class="form-control" name="reference" placeholder="Optional">
        </div>
        <div class="form-group"><label class="form-label">Note</label>
          <input class="form-control" name="note" placeholder="Optional">
        </div>
        <button class="btn btn-primary" type="submit">${esc(t("recordPayment"))}</button>
      </form>`
    );
  }

  function renderPaymentHistory() {
    return panel(
      "Payment history",
      table(
        ["Date", "Student", "Amount", "Method", "Reference", "Note"],
        D().payments.map(
          (p) => `<tr>
          <td>${esc(p.date)}</td>
          <td>${esc(W().studentName(p.studentId))}</td>
          <td>${fmtMoney(p.amount)}</td>
          <td>${esc(p.method)}</td>
          <td>${esc(p.reference)}</td>
          <td>${esc(p.note || "")}</td>
        </tr>`
        )
      )
    );
  }

  function renderFeeBalances() {
    return renderFeesAdmin();
  }

  function renderParents() {
    return panel(
      "Parents & guardians",
      table(
        ["Name", "Phone", "Email", "Children"],
        D().parents.map(
          (p) => `<tr>
          <td><strong>${esc(p.name)}</strong></td>
          <td>${esc(p.phone)}</td>
          <td>${esc(p.email)}</td>
          <td>${esc(p.children.map((id) => W().studentName(id)).join(", "))}</td>
        </tr>`
        )
      )
    );
  }

  function renderCommunication() {
    return panel(
      t("announcements"),
      `<div style="display:grid;gap:12px">${D()
        .announcements.map(
          (a) => `<div class="glass" style="padding:14px;border-radius:14px">
          <div style="display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap">
            <strong>${esc(a.title)}</strong>
            <span class="soft" style="font-size:0.8rem">${esc(a.date)}</span>
          </div>
          <p class="muted" style="margin-top:8px">${esc(a.message)}</p>
          <div class="soft" style="margin-top:8px;font-size:0.8rem">Audience: ${esc((a.audience || []).join(", "))}</div>
        </div>`
        )
        .join("")}</div>`,
      session().role === "SCHOOL_ADMIN" || session().role === "HEAD_TEACHER"
        ? `<button class="btn btn-primary btn-sm" data-open-modal="announce">${esc(t("create"))}</button>`
        : ""
    );
  }

  function renderTimetable() {
    return panel(
      "Weekly timetable",
      table(
        ["Day", "P1", "P2", "P3", "P4", "P5", "P6"],
        D().timetable.map((row) => `<tr><td><strong>${esc(row.day)}</strong></td>${row.periods.map((p) => `<td>${esc(p)}</td>`).join("")}</tr>`)
      )
    );
  }

  function renderMyProfile() {
    const s = session();
    return panel(
      "My profile",
      `<div class="grid-2">
        <div class="glass" style="padding:18px;border-radius:16px">
          <div class="user-avatar" style="width:56px;height:56px;font-size:1.3rem;margin-bottom:12px">${esc(s.avatar)}</div>
          <h3>${esc(s.name)}</h3>
          <p class="muted">${esc(s.email)}</p>
          <p class="mt-12"><span class="badge badge-success">${esc(Auth().roleLabel(s.role, currentLang))}</span></p>
        </div>
        <div class="glass" style="padding:18px;border-radius:16px">
          <p><strong>User ID:</strong> ${esc(s.userId)}</p>
          <p class="mt-8"><strong>School ID:</strong> ${esc(s.schoolId || "—")}</p>
          <p class="mt-8"><strong>Session started:</strong> ${esc(new Date(s.loggedInAt).toLocaleString())}</p>
        </div>
      </div>`
    );
  }

  function renderMyClasses() {
    const tch = D().teachers.find((x) => x.id === "TCH001");
    const classes = D().classes.filter((c) => (tch?.classes || []).includes(c.id));
    return panel(
      "My classes",
      table(
        ["Class", "Level", "Students"],
        classes.map((c) => {
          const n = D().students.filter((s) => s.classId === c.id).length;
          return `<tr><td><strong>${esc(c.name)}</strong></td><td>${esc(c.level)}</td><td>${n}</td></tr>`;
        })
      )
    );
  }

  function renderMySubjects() {
    const tch = D().teachers.find((x) => x.id === "TCH001");
    return panel(
      "My subjects",
      table(
        ["Subject", "Code", "Category"],
        (tch?.subjects || []).map((id) => {
          const s = W().getSubject(id);
          return `<tr><td><strong>${esc(s?.name || id)}</strong></td><td>${esc(s?.code || "")}</td><td>${esc(s?.category || "")}</td></tr>`;
        })
      )
    );
  }

  function renderMyAttendance() {
    const sid = session().studentId;
    return panel(
      "My attendance",
      table(
        ["Date", "Status"],
        D().attendance
          .filter((a) => a.studentId === sid)
          .map((a) => `<tr><td>${esc(a.date)}</td><td>${statusBadge(a.status)}</td></tr>`)
      )
    );
  }

  function renderMyResults() {
    const sid = session().studentId;
    return panel(
      "My published results",
      table(
        ["Exam", "Subject", "Marks", "Grade"],
        D().results
          .filter((r) => r.studentId === sid && r.status === "PUBLISHED")
          .map((r) => {
            const exam = D().examinations.find((e) => e.id === r.examinationId);
            return `<tr>
              <td>${esc(exam?.name || "")}</td>
              <td>${esc(W().getSubject(r.subjectId)?.name || "")}</td>
              <td>${r.marks}/${r.maxMarks}</td>
              <td>${W().grade(r.marks, r.maxMarks)}</td>
            </tr>`;
          })
      )
    );
  }

  function renderMyFeeBalance() {
    const sid = session().studentId;
    return panel(
      "Fee balance",
      table(
        ["Fee", "Amount", "Paid", "Balance", "Status"],
        D().studentFees
          .filter((f) => f.studentId === sid)
          .map((f) => {
            const fs = D().feeStructures.find((x) => x.id === f.feeStructureId);
            return `<tr>
              <td>${esc(fs?.name || "")}</td>
              <td>${fmtMoney(f.amount)}</td>
              <td>${fmtMoney(f.paid)}</td>
              <td><strong>${fmtMoney(f.balance)}</strong></td>
              <td>${statusBadge(f.status)}</td>
            </tr>`;
          })
      )
    );
  }

  function renderMyChildren() {
    const pid = session().parentId;
    const parent = D().parents.find((p) => p.id === pid);
    const children = D().students.filter((s) => (parent?.children || []).includes(s.id));
    return panel(
      "My children",
      table(
        ["Name", "Admission", "Class", "Status"],
        children.map((c) => `<tr>
          <td><strong>${esc(c.firstName + " " + c.lastName)}</strong></td>
          <td>${esc(c.admissionNo)}</td>
          <td>${esc(W().getClass(c.classId)?.name || "")}</td>
          <td>${statusBadge(c.status)}</td>
        </tr>`)
      )
    );
  }

  function renderChildAttendance() {
    const pid = session().parentId;
    const parent = D().parents.find((p) => p.id === pid);
    const ids = parent?.children || [];
    return panel(
      "Child attendance",
      table(
        ["Date", "Child", "Status"],
        D().attendance
          .filter((a) => ids.includes(a.studentId))
          .map((a) => `<tr>
            <td>${esc(a.date)}</td>
            <td>${esc(W().studentName(a.studentId))}</td>
            <td>${statusBadge(a.status)}</td>
          </tr>`)
      )
    );
  }

  function renderChildResults() {
    const pid = session().parentId;
    const parent = D().parents.find((p) => p.id === pid);
    const ids = parent?.children || [];
    return panel(
      "Child published results",
      table(
        ["Child", "Exam", "Subject", "Marks", "Grade"],
        D().results
          .filter((r) => ids.includes(r.studentId) && r.status === "PUBLISHED")
          .map((r) => {
            const exam = D().examinations.find((e) => e.id === r.examinationId);
            return `<tr>
              <td>${esc(W().studentName(r.studentId))}</td>
              <td>${esc(exam?.name || "")}</td>
              <td>${esc(W().getSubject(r.subjectId)?.name || "")}</td>
              <td>${r.marks}/${r.maxMarks}</td>
              <td>${W().grade(r.marks, r.maxMarks)}</td>
            </tr>`;
          })
      )
    );
  }

  function renderChildFees() {
    const pid = session().parentId;
    const parent = D().parents.find((p) => p.id === pid);
    const ids = parent?.children || [];
    return panel(
      "Children fee balances",
      table(
        ["Child", "Fee", "Balance", "Status"],
        D().studentFees
          .filter((f) => ids.includes(f.studentId))
          .map((f) => {
            const fs = D().feeStructures.find((x) => x.id === f.feeStructureId);
            return `<tr>
              <td>${esc(W().studentName(f.studentId))}</td>
              <td>${esc(fs?.name || "")}</td>
              <td><strong>${fmtMoney(f.balance)}</strong></td>
              <td>${statusBadge(f.status)}</td>
            </tr>`;
          })
      )
    );
  }

  function renderGenericReport() {
    return panel(
      "Reports",
      `<div class="grid-3">
        <div class="kpi-card"><div class="kpi-label">${esc(t("students"))}</div><div class="kpi-value">${D().students.length}</div></div>
        <div class="kpi-card"><div class="kpi-label">${esc(t("teachers"))}</div><div class="kpi-value">${D().teachers.length}</div></div>
        <div class="kpi-card"><div class="kpi-label">${esc(t("results"))}</div><div class="kpi-value">${D().results.length}</div></div>
      </div>
      <p class="muted mt-16">Export-ready summaries will connect to the FastAPI reporting endpoints in the next integration stage.</p>`
    );
  }

  function renderSettings() {
    return panel(
      "Settings",
      `<div class="grid-2">
        <div class="glass" style="padding:16px;border-radius:14px">
          <h4 style="margin-bottom:10px">${esc(t("language"))}</h4>
          <div class="ctrl-group">
            <button class="ctrl-btn ${currentLang === "en" ? "active" : ""}" data-lang-btn="en">English</button>
            <button class="ctrl-btn ${currentLang === "sw" ? "active" : ""}" data-lang-btn="sw">Kiswahili</button>
          </div>
        </div>
        <div class="glass" style="padding:16px;border-radius:14px">
          <h4 style="margin-bottom:10px">${esc(t("theme"))}</h4>
          <div class="ctrl-group">
            <button class="ctrl-btn ${currentTheme === "light" ? "active" : ""}" data-theme-btn="light">Light</button>
            <button class="ctrl-btn ${currentTheme === "dark" ? "active" : ""}" data-theme-btn="dark">Dark</button>
          </div>
        </div>
      </div>
      <div class="mt-16">
        <button class="btn btn-ghost" id="resetDataBtn">Reset demo data</button>
      </div>`
    );
  }

  /* ---------- Modals ---------- */
  function closeModal() {
    $("modalRoot").innerHTML = "";
  }

  function openReviewModal(resultId) {
    const r = D().results.find((x) => x.id === resultId);
    if (!r) return;
    $("modalRoot").innerHTML = `
      <div class="modal-backdrop" id="modalBackdrop">
        <div class="modal">
          <div class="modal-header">
            <h3>Review result</h3>
            <button class="modal-close" id="modalCloseBtn">✕</button>
          </div>
          <p class="muted">${esc(W().studentName(r.studentId))} · ${esc(W().getSubject(r.subjectId)?.name || "")} · ${r.marks}/${r.maxMarks}</p>
          <div class="form-group mt-12">
            <label class="form-label">Review note</label>
            <textarea class="form-control" id="reviewNote" rows="3" placeholder="Required when returning for correction"></textarea>
          </div>
          <div class="modal-footer">
            <button class="btn btn-ghost" id="modalCancelBtn">${esc(t("cancel"))}</button>
            <button class="btn btn-danger" id="returnResult">${esc(t("returnForCorrection"))}</button>
            <button class="btn btn-success" id="approveResult">${esc(t("approve"))}</button>
          </div>
        </div>
      </div>`;
    $("modalCloseBtn").onclick = closeModal;
    $("modalCancelBtn").onclick = closeModal;
    $("modalBackdrop").addEventListener("click", (e) => {
      if (e.target.id === "modalBackdrop") closeModal();
    });
    $("returnResult").onclick = () => {
      try {
        W().reviewResult(resultId, "RETURNED", $("reviewNote").value);
        closeModal();
        toast("Result returned for correction.");
        renderNavigation();
        renderPage();
      } catch (err) {
        toast(err.message, "error");
      }
    };
    $("approveResult").onclick = () => {
      try {
        W().reviewResult(resultId, "APPROVED", $("reviewNote").value || "Reviewed and approved.");
        closeModal();
        toast("Result approved.");
        renderNavigation();
        renderPage();
      } catch (err) {
        toast(err.message, "error");
      }
    };
  }

  function openModal(type) {
    const defs = {
      student: {
        title: "Add student",
        fields: [
          ["firstName", "First name", "text", true],
          ["lastName", "Last name", "text", true],
          ["classId", "Class", "select", true, D().classes.map((c) => [c.id, c.name])],
          ["gender", "Gender", "select", true, [["M", "Male"], ["F", "Female"]]]
        ],
        run: (f) => W().addStudent(f),
        message: "Student added."
      },
      announce: {
        title: "New announcement",
        fields: [
          ["title", "Title", "text", true],
          ["message", "Message", "text", true]
        ],
        run: (f) => W().addAnnouncement(f),
        message: "Announcement published."
      },
      exam: {
        title: "Create examination",
        fields: [
          ["name", "Examination name", "text", true],
          ["type", "Type", "select", true, ["WEEKLY", "MONTHLY", "MIDTERM", "ANNUAL", "FINAL"].map((x) => [x, x])],
          ["startDate", "Start date", "date", true],
          ["endDate", "End date", "date", true]
        ],
        run: (f) => {
          const e = {
            id: W().id("EXM"),
            name: f.name,
            type: f.type,
            academicYear: "2026",
            startDate: f.startDate,
            endDate: f.endDate,
            status: "UPCOMING",
            schoolId: "SCH001"
          };
          D().examinations.push(e);
          Store().save();
          return e;
        },
        message: "Examination created."
      }
    };
    const d = defs[type];
    if (!d) return;
    const fieldHtml = d.fields
      .map(([name, label, input, required, options]) => {
        if (input === "select") {
          const opts = (options || []).map((o) => {
            const [v, l] = Array.isArray(o) ? o : [o, o];
            return `<option value="${esc(v)}">${esc(l)}</option>`;
          });
          return `<div class="form-group"><label class="form-label">${esc(label)}</label>
            <select class="form-control" name="${name}" ${required ? "required" : ""}>${opts.join("")}</select></div>`;
        }
        return `<div class="form-group"><label class="form-label">${esc(label)}</label>
          <input class="form-control" type="${input}" name="${name}" ${required ? "required" : ""}></div>`;
      })
      .join("");

    $("modalRoot").innerHTML = `
      <div class="modal-backdrop" id="modalBackdrop">
        <div class="modal">
          <div class="modal-header">
            <h3>${esc(d.title)}</h3>
            <button class="modal-close" id="modalCloseBtn">✕</button>
          </div>
          <form id="workflowForm">${fieldHtml}
            <div class="modal-footer">
              <button type="button" class="btn btn-ghost" id="modalCancelBtn">${esc(t("cancel"))}</button>
              <button type="submit" class="btn btn-primary">${esc(t("save"))}</button>
            </div>
          </form>
        </div>
      </div>`;
    $("modalCloseBtn").onclick = closeModal;
    $("modalCancelBtn").onclick = closeModal;
    $("modalBackdrop").addEventListener("click", (e) => {
      if (e.target.id === "modalBackdrop") closeModal();
    });
    $("workflowForm").onsubmit = (e) => {
      e.preventDefault();
      const form = e.target;
      if (!form.reportValidity()) return;
      const f = Object.fromEntries(new FormData(form).entries());
      try {
        d.run(f);
        closeModal();
        toast(d.message);
        renderPage();
      } catch (err) {
        toast(err.message, "error");
      }
    };
  }

  /* ---------- Events ---------- */
  function bindPageEvents() {
    $("contentArea").querySelectorAll("[data-school-approve]").forEach((btn) => {
      btn.addEventListener("click", () => {
        try {
          W().schoolDecision(btn.dataset.schoolApprove, "APPROVED");
          toast("School registration approved.");
          renderNavigation();
          renderPage();
        } catch (e) {
          toast(e.message, "error");
        }
      });
    });
    $("contentArea").querySelectorAll("[data-school-reject]").forEach((btn) => {
      btn.addEventListener("click", () => {
        try {
          W().schoolDecision(btn.dataset.schoolReject, "REJECTED");
          toast("School registration rejected.");
          renderNavigation();
          renderPage();
        } catch (e) {
          toast(e.message, "error");
        }
      });
    });
    $("contentArea").querySelectorAll("[data-review]").forEach((btn) => {
      btn.addEventListener("click", () => openReviewModal(btn.dataset.review));
    });
    $("contentArea").querySelectorAll("[data-publish-exam]").forEach((btn) => {
      btn.addEventListener("click", () => {
        try {
          const n = W().publishResults(btn.dataset.publishExam);
          toast(`${n} result(s) published.`);
          renderPage();
        } catch (e) {
          toast(e.message, "error");
        }
      });
    });
    $("contentArea").querySelectorAll("[data-publish-all]").forEach((btn) => {
      btn.addEventListener("click", () => {
        try {
          const ids = [...new Set(D().results.filter((r) => r.status === "APPROVED").map((r) => r.examinationId))];
          let total = 0;
          ids.forEach((id) => {
            total += W().publishResults(id);
          });
          toast(`${total} result(s) published.`);
          renderPage();
        } catch (e) {
          toast(e.message, "error");
        }
      });
    });
    $("contentArea").querySelectorAll("[data-quick]").forEach((b) => {
      b.addEventListener("click", () => {
        const target = b.dataset.quick;
        if (Auth().canAccessPage(target)) {
          currentPage = target;
          renderNavigation();
          renderPage();
        } else toast("Not available for this role.", "error");
      });
    });
    $("contentArea").querySelectorAll("[data-attendance]").forEach((sel) => {
      sel.addEventListener("change", (e) => {
        W().markAttendance(e.target.dataset.attendance, e.target.value);
        toast("Attendance updated.");
      });
    });
    $("contentArea").querySelectorAll("[data-open-modal]").forEach((b) => {
      b.addEventListener("click", () => openModal(b.dataset.openModal));
    });
    $("contentArea").querySelectorAll("[data-lang-btn]").forEach((b) => {
      b.addEventListener("click", () => setLang(b.dataset.langBtn));
    });
    $("contentArea").querySelectorAll("[data-theme-btn]").forEach((b) => {
      b.addEventListener("click", () => setTheme(b.dataset.themeBtn));
    });
    const resetBtn = $("resetDataBtn");
    if (resetBtn) {
      resetBtn.onclick = () => {
        Store().reset();
        toast("Demo data reset.");
        renderNavigation();
        renderPage();
      };
    }
    const marksForm = $("marksForm");
    if (marksForm) {
      marksForm.onsubmit = (e) => {
        e.preventDefault();
        const f = Object.fromEntries(new FormData(marksForm).entries());
        try {
          W().submitResult(f);
          toast("Marks submitted for review.");
          marksForm.reset();
          renderNavigation();
        } catch (err) {
          toast(err.message, "error");
        }
      };
    }
    const paymentForm = $("paymentForm");
    if (paymentForm) {
      paymentForm.onsubmit = (e) => {
        e.preventDefault();
        const f = Object.fromEntries(new FormData(paymentForm).entries());
        try {
          W().recordPayment(f);
          toast("Payment recorded.");
          paymentForm.reset();
          renderPage();
        } catch (err) {
          toast(err.message, "error");
        }
      };
    }
  }

  function bindGlobal() {
    // Auth tabs
    $("tabSignIn").addEventListener("click", () => {
      $("tabSignIn").classList.add("active");
      $("tabRegister").classList.remove("active");
      $("signInPanel").classList.remove("hidden");
      $("registerPanel").classList.add("hidden");
    });
    $("tabRegister").addEventListener("click", () => {
      $("tabRegister").classList.add("active");
      $("tabSignIn").classList.remove("active");
      $("registerPanel").classList.remove("hidden");
      $("signInPanel").classList.add("hidden");
    });

    $("loginForm").addEventListener("submit", (e) => {
      e.preventDefault();
      const email = $("loginEmail").value;
      const password = $("loginPassword").value;
      try {
        Auth().loginWithCredentials(email, password);
        currentPage = "Dashboard";
        showApp();
        toast(currentLang === "sw" ? "Umefanikiwa kuingia." : "Signed in successfully.");
      } catch (err) {
        toast(err.message, "error");
      }
    });

    $("roleGrid").addEventListener("click", (e) => {
      const btn = e.target.closest("[data-demo-role]");
      if (!btn) return;
      try {
        Auth().loginWithRole(btn.dataset.demoRole);
        currentPage = "Dashboard";
        showApp();
        toast(currentLang === "sw" ? "Jukumu la demo limechaguliwa." : "Demo role activated.");
      } catch (err) {
        toast(err.message, "error");
      }
    });

    $("registerForm").addEventListener("submit", (e) => {
      e.preventDefault();
      const f = Object.fromEntries(new FormData(e.target).entries());
      try {
        W().submitSchoolRegistration(f);
        toast(currentLang === "sw" ? "Ombi la usajili limewasilishwa." : "Registration submitted for Super Admin review.");
        e.target.reset();
        $("tabSignIn").click();
      } catch (err) {
        toast(err.message, "error");
      }
    });

    $("logoutBtn").addEventListener("click", () => { Auth().logout(); showLanding(); });

    $("roleSwitcher").addEventListener("change", (e) => {
      Auth().loginWithRole(e.target.value);
      currentPage = "Dashboard";
      renderShell();
      renderPage();
      toast(currentLang === "sw" ? "Jukumu limebadilishwa." : "Role switched.");
    });

    $("sidebarNav").addEventListener("click", (e) => {
      const btn = e.target.closest("[data-page]");
      if (!btn) return;
      currentPage = btn.dataset.page;
      renderNavigation();
      renderPage();
      closeMobile();
    });

    $("menuToggle").addEventListener("click", () => {
      $("sidebar").classList.add("open");
      $("mobileOverlay").classList.add("show");
    });
    $("sidebarClose").addEventListener("click", closeMobile);
    $("mobileOverlay").addEventListener("click", closeMobile);

    document.querySelectorAll("[data-lang-btn]").forEach((b) => {
      b.addEventListener("click", () => setLang(b.dataset.langBtn));
    });
    document.querySelectorAll("[data-theme-btn]").forEach((b) => {
      b.addEventListener("click", () => setTheme(b.dataset.themeBtn));
    });
  }

  function closeMobile() {
    $("sidebar").classList.remove("open");
    $("mobileOverlay").classList.remove("show");
  }

  function init() {
    applyPrefs();
    bindGlobal();
    renderAuthStatic();
    // Back to landing from auth
    const back = $("authBackHome");
    if (back) back.addEventListener("click", () => showLanding());
    if (Auth().isAuthenticated()) showApp();
    else showLanding();
  }

  document.addEventListener("DOMContentLoaded", init);
})();
