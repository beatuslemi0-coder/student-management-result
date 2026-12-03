/* Authentication, session, and RBAC */
(function () {
  const D = () => window.SMRS_DATA;
  const Store = () => window.SMRS_STORE;

  const ROLE_PAGES = {
    SUPER_ADMIN: [
      "Dashboard",
      "School Registrations",
      "All Schools",
      "System Users",
      "System Reports",
      "System Settings"
    ],
    SCHOOL_ADMIN: [
      "Dashboard",
      "Students",
      "Teachers",
      "Classes & Subjects",
      "Attendance",
      "Examinations",
      "Results",
      "Fees & Payments",
      "Parents & Guardians",
      "Communication",
      "Reports",
      "Settings"
    ],
    HEAD_TEACHER: [
      "Dashboard",
      "Teachers",
      "Classes & Subjects",
      "Examinations",
      "Review Results",
      "Published Results",
      "Attendance Overview",
      "Academic Reports",
      "Announcements",
      "My Profile"
    ],
    TEACHER: [
      "Dashboard",
      "My Classes",
      "My Subjects",
      "Student Attendance",
      "Enter Marks",
      "My Examinations",
      "Student Results",
      "Timetable",
      "Announcements",
      "My Profile"
    ],
    ACCOUNTANT: [
      "Dashboard",
      "Fee Structures",
      "Record Payments",
      "Payment History",
      "Student Fee Balances",
      "Fee Statements",
      "Financial Reports",
      "My Profile"
    ],
    STUDENT: [
      "Dashboard",
      "My Profile",
      "My Timetable",
      "My Attendance",
      "My Results",
      "Fee Balance",
      "Announcements"
    ],
    PARENT: [
      "Dashboard",
      "My Children",
      "Child Attendance",
      "Child Results",
      "Fee Balances",
      "Payments / Statements",
      "Announcements",
      "Communication",
      "My Profile"
    ]
  };

  const ROLE_NAMES = {
    SUPER_ADMIN: { en: "Super Administrator", sw: "Msimamizi Mkuu" },
    SCHOOL_ADMIN: { en: "School Administrator", sw: "Msimamizi wa Shule" },
    HEAD_TEACHER: { en: "Head Teacher", sw: "Mwalimu Mkuu" },
    TEACHER: { en: "Teacher", sw: "Mwalimu" },
    ACCOUNTANT: { en: "Accountant", sw: "Mhasibu" },
    STUDENT: { en: "Student", sw: "Mwanafunzi" },
    PARENT: { en: "Parent / Guardian", sw: "Mzazi / Mlezi" }
  };

  const ROLE_DESCRIPTIONS = {
    SUPER_ADMIN: { en: "Platform governance & school approvals", sw: "Usimamizi wa jukwaa na kuidhinisha shule" },
    SCHOOL_ADMIN: { en: "School operations & publishing", sw: "Uendeshaji wa shule na uchapishaji" },
    HEAD_TEACHER: { en: "Academic oversight & mark review", sw: "Usimamizi wa kitaaluma na ukaguzi wa alama" },
    TEACHER: { en: "Classes, attendance & marks entry", sw: "Madarasa, mahudhurio na kuingiza alama" },
    ACCOUNTANT: { en: "Fees, payments & statements", sw: "Ada, malipo na taarifa za fedha" },
    STUDENT: { en: "Personal academic portal", sw: "Langoni la mtu binafsi la kitaaluma" },
    PARENT: { en: "Linked children overview", sw: "Muhtasari wa watoto waliosajiliwa" }
  };

  function loginWithRole(role) {
    const user = D().demoUsers[role];
    if (!user) throw new Error("Unknown role");
    const session = {
      userId: user.id,
      role: user.role,
      schoolId: user.schoolId,
      name: user.name,
      email: user.email,
      avatar: user.avatar,
      teacherId: user.teacherId || null,
      studentId: user.studentId || null,
      parentId: user.parentId || null,
      loggedInAt: new Date().toISOString()
    };
    Store().setSession(session);
    return session;
  }

  function loginWithCredentials(email, password) {
    // Demo: any non-empty password works; match email to demo user if possible
    if (!email || !password) throw new Error("Email and password are required.");
    const users = Object.values(D().demoUsers);
    const match = users.find((u) => u.email.toLowerCase() === email.trim().toLowerCase());
    const role = match ? match.role : "SCHOOL_ADMIN";
    return loginWithRole(role);
  }

  function logout() {
    Store().setSession(null);
  }

  function getSession() {
    return Store().getSession();
  }

  function isAuthenticated() {
    return !!getSession();
  }

  function canAccessPage(page, role) {
    const r = role || (getSession() && getSession().role);
    if (!r) return false;
    return (ROLE_PAGES[r] || []).includes(page);
  }

  function assertPage(page) {
    if (!canAccessPage(page)) {
      const err = new Error("403");
      err.code = 403;
      throw err;
    }
  }

  function pagesFor(role) {
    return ROLE_PAGES[role] || [];
  }

  function roleLabel(role, lang) {
    const l = lang || (Store().getPrefs().lang || "en");
    return (ROLE_NAMES[role] && ROLE_NAMES[role][l]) || role;
  }

  function roleDesc(role, lang) {
    const l = lang || (Store().getPrefs().lang || "en");
    return (ROLE_DESCRIPTIONS[role] && ROLE_DESCRIPTIONS[role][l]) || "";
  }

  window.SMRS_AUTH = {
    ROLE_PAGES,
    ROLE_NAMES,
    ROLE_DESCRIPTIONS,
    loginWithRole,
    loginWithCredentials,
    logout,
    getSession,
    isAuthenticated,
    canAccessPage,
    assertPage,
    pagesFor,
    roleLabel,
    roleDesc
  };
})();
