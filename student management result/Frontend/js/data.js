/* SMRS demo data + localStorage persistence */
(function () {
  const STORAGE_KEY = "smrs_data_v1";
  const SESSION_KEY = "smrs_session_v1";
  const PREFS_KEY = "smrs_prefs_v1";

  const seed = {
    config: {
      systemName: "Student Management & Result System",
      shortName: "SMRS",
      version: "2.0",
      currentAcademicYear: "2026",
      currentSchoolId: "SCH001",
      currency: "TSh"
    },
    schools: [
      {
        id: "SCH001",
        name: "Mwanga Secondary School",
        code: "MWG001",
        type: "SECONDARY",
        region: "Mbeya",
        district: "Mbeya",
        address: "Mbeya, Tanzania",
        phone: "+255 700 111 222",
        email: "info@mwangaschool.ac.tz",
        status: "ACTIVE",
        registrationDate: "2025-01-15",
        studentCount: 450,
        teacherCount: 28
      },
      {
        id: "SCH002",
        name: "Bright Future Primary School",
        code: "BFP001",
        type: "PRIMARY",
        region: "Dar es Salaam",
        district: "Kinondoni",
        address: "Kinondoni, Dar es Salaam",
        phone: "+255 700 333 444",
        email: "info@brightfuture.ac.tz",
        status: "ACTIVE",
        registrationDate: "2025-03-10",
        studentCount: 320,
        teacherCount: 18
      }
    ],
    schoolRegistrations: [
      {
        id: "REG001",
        schoolName: "Green Valley Secondary School",
        schoolType: "SECONDARY",
        region: "Iringa",
        district: "Iringa",
        contactPerson: "Peter Mushi",
        email: "greenvalley@example.com",
        phone: "+255 700 555 666",
        submittedDate: "2026-11-20",
        status: "PENDING"
      },
      {
        id: "REG002",
        schoolName: "Little Stars Primary School",
        schoolType: "PRIMARY",
        region: "Dodoma",
        district: "Dodoma",
        contactPerson: "Mary John",
        email: "littlestars@example.com",
        phone: "+255 700 777 888",
        submittedDate: "2026-11-22",
        status: "PENDING"
      }
    ],
    demoUsers: {
      SUPER_ADMIN: {
        id: "USR001",
        name: "System Administrator",
        email: "superadmin@smrs.com",
        role: "SUPER_ADMIN",
        schoolId: null,
        avatar: "S"
      },
      SCHOOL_ADMIN: {
        id: "USR002",
        name: "Beatus Lemi",
        email: "admin@mwangaschool.ac.tz",
        role: "SCHOOL_ADMIN",
        schoolId: "SCH001",
        avatar: "B"
      },
      HEAD_TEACHER: {
        id: "USR003",
        name: "John Mwakyusa",
        email: "headteacher@mwangaschool.ac.tz",
        role: "HEAD_TEACHER",
        schoolId: "SCH001",
        avatar: "J"
      },
      TEACHER: {
        id: "USR004",
        name: "Jane Mwakyusa",
        email: "teacher@mwangaschool.ac.tz",
        role: "TEACHER",
        schoolId: "SCH001",
        teacherId: "TCH001",
        avatar: "J"
      },
      ACCOUNTANT: {
        id: "USR005",
        name: "David Peter",
        email: "accountant@mwangaschool.ac.tz",
        role: "ACCOUNTANT",
        schoolId: "SCH001",
        avatar: "D"
      },
      STUDENT: {
        id: "USR006",
        name: "Amina Joseph",
        email: "amina@student.smrs.com",
        role: "STUDENT",
        schoolId: "SCH001",
        studentId: "STU001",
        avatar: "A"
      },
      PARENT: {
        id: "USR007",
        name: "Grace Mwaka",
        email: "grace@parent.smrs.com",
        role: "PARENT",
        schoolId: "SCH001",
        parentId: "PAR001",
        avatar: "G"
      }
    },
    students: [
      {
        id: "STU001",
        firstName: "Amina",
        lastName: "Joseph",
        admissionNo: "MWG/2024/001",
        classId: "CLS001",
        gender: "F",
        dob: "2009-04-12",
        parentId: "PAR001",
        status: "ACTIVE",
        schoolId: "SCH001"
      },
      {
        id: "STU002",
        firstName: "James",
        lastName: "Kileo",
        admissionNo: "MWG/2024/002",
        classId: "CLS001",
        gender: "M",
        dob: "2009-08-03",
        parentId: "PAR002",
        status: "ACTIVE",
        schoolId: "SCH001"
      },
      {
        id: "STU003",
        firstName: "Neema",
        lastName: "Hassan",
        admissionNo: "MWG/2024/003",
        classId: "CLS002",
        gender: "F",
        dob: "2008-11-21",
        parentId: "PAR001",
        status: "ACTIVE",
        schoolId: "SCH001"
      },
      {
        id: "STU004",
        firstName: "Baraka",
        lastName: "Massawe",
        admissionNo: "MWG/2023/014",
        classId: "CLS002",
        gender: "M",
        dob: "2008-02-17",
        parentId: "PAR003",
        status: "ACTIVE",
        schoolId: "SCH001"
      }
    ],
    parents: [
      {
        id: "PAR001",
        name: "Grace Mwaka",
        phone: "+255 712 100 200",
        email: "grace@parent.smrs.com",
        children: ["STU001", "STU003"]
      },
      {
        id: "PAR002",
        name: "Emmanuel Kileo",
        phone: "+255 713 200 300",
        email: "emmanuel@parent.smrs.com",
        children: ["STU002"]
      },
      {
        id: "PAR003",
        name: "Asha Massawe",
        phone: "+255 714 300 400",
        email: "asha@parent.smrs.com",
        children: ["STU004"]
      }
    ],
    teachers: [
      {
        id: "TCH001",
        name: "Jane Mwakyusa",
        email: "teacher@mwangaschool.ac.tz",
        phone: "+255 715 111 222",
        subjects: ["SUB001", "SUB002"],
        classes: ["CLS001", "CLS002"],
        status: "ACTIVE"
      },
      {
        id: "TCH002",
        name: "Peter Ndonde",
        email: "peter@mwangaschool.ac.tz",
        phone: "+255 716 222 333",
        subjects: ["SUB003"],
        classes: ["CLS001"],
        status: "ACTIVE"
      },
      {
        id: "TCH003",
        name: "Fatuma Ally",
        email: "fatuma@mwangaschool.ac.tz",
        phone: "+255 717 333 444",
        subjects: ["SUB004", "SUB005"],
        classes: ["CLS002"],
        status: "ACTIVE"
      }
    ],
    classes: [
      { id: "CLS001", name: "Form 2A", level: "Form 2", stream: "A", capacity: 45, classTeacherId: "TCH001" },
      { id: "CLS002", name: "Form 3B", level: "Form 3", stream: "B", capacity: 42, classTeacherId: "TCH003" }
    ],
    subjects: [
      { id: "SUB001", name: "Mathematics", code: "MATH", category: "Core" },
      { id: "SUB002", name: "English", code: "ENG", category: "Core" },
      { id: "SUB003", name: "Physics", code: "PHY", category: "Science" },
      { id: "SUB004", name: "Kiswahili", code: "KIS", category: "Core" },
      { id: "SUB005", name: "Biology", code: "BIO", category: "Science" }
    ],
    teacherAssignments: [
      { teacherId: "TCH001", subjectId: "SUB001", classId: "CLS001" },
      { teacherId: "TCH001", subjectId: "SUB002", classId: "CLS002" },
      { teacherId: "TCH002", subjectId: "SUB003", classId: "CLS001" },
      { teacherId: "TCH003", subjectId: "SUB004", classId: "CLS002" },
      { teacherId: "TCH003", subjectId: "SUB005", classId: "CLS002" }
    ],
    attendance: [
      { id: "ATT001", studentId: "STU001", classId: "CLS001", date: "2026-12-01", status: "PRESENT", markedBy: "TCH001" },
      { id: "ATT002", studentId: "STU002", classId: "CLS001", date: "2026-12-01", status: "PRESENT", markedBy: "TCH001" },
      { id: "ATT003", studentId: "STU003", classId: "CLS002", date: "2026-12-01", status: "ABSENT", markedBy: "TCH003" },
      { id: "ATT004", studentId: "STU004", classId: "CLS002", date: "2026-12-01", status: "LATE", markedBy: "TCH003" },
      { id: "ATT005", studentId: "STU001", classId: "CLS001", date: "2026-12-02", status: "PRESENT", markedBy: "TCH001" },
      { id: "ATT006", studentId: "STU002", classId: "CLS001", date: "2026-12-02", status: "LATE", markedBy: "TCH001" }
    ],
    examinations: [
      {
        id: "EXM001",
        name: "Midterm Examination 2026",
        type: "MIDTERM",
        academicYear: "2026",
        startDate: "2026-11-10",
        endDate: "2026-11-20",
        status: "COMPLETED",
        schoolId: "SCH001"
      },
      {
        id: "EXM002",
        name: "Weekly Test — Week 48",
        type: "WEEKLY",
        academicYear: "2026",
        startDate: "2026-11-25",
        endDate: "2026-11-26",
        status: "COMPLETED",
        schoolId: "SCH001"
      },
      {
        id: "EXM003",
        name: "Annual Examination 2026",
        type: "ANNUAL",
        academicYear: "2026",
        startDate: "2026-12-10",
        endDate: "2026-12-20",
        status: "UPCOMING",
        schoolId: "SCH001"
      }
    ],
    results: [
      {
        id: "RES001",
        examinationId: "EXM001",
        studentId: "STU001",
        subjectId: "SUB001",
        marks: 78,
        maxMarks: 100,
        status: "PUBLISHED",
        teacherId: "TCH001",
        reviewedBy: "USR003",
        remarks: "Published"
      },
      {
        id: "RES002",
        examinationId: "EXM001",
        studentId: "STU001",
        subjectId: "SUB002",
        marks: 85,
        maxMarks: 100,
        status: "PUBLISHED",
        teacherId: "TCH001",
        reviewedBy: "USR003",
        remarks: "Published"
      },
      {
        id: "RES003",
        examinationId: "EXM002",
        studentId: "STU002",
        subjectId: "SUB001",
        marks: 62,
        maxMarks: 100,
        status: "SUBMITTED",
        teacherId: "TCH001",
        reviewedBy: null,
        remarks: "Submitted for review"
      },
      {
        id: "RES004",
        examinationId: "EXM002",
        studentId: "STU003",
        subjectId: "SUB004",
        marks: 91,
        maxMarks: 100,
        status: "APPROVED",
        teacherId: "TCH003",
        reviewedBy: "USR003",
        remarks: "Approved — ready to publish"
      },
      {
        id: "RES005",
        examinationId: "EXM002",
        studentId: "STU004",
        subjectId: "SUB005",
        marks: 55,
        maxMarks: 100,
        status: "RETURNED",
        teacherId: "TCH003",
        reviewedBy: "USR003",
        remarks: "Please recheck practical component"
      }
    ],
    feeStructures: [
      { id: "FEE001", name: "Tuition Fee — Term 1", amount: 350000, academicYear: "2026", classId: null },
      { id: "FEE002", name: "Boarding Fee — Term 1", amount: 450000, academicYear: "2026", classId: null },
      { id: "FEE003", name: "Examination Fee", amount: 45000, academicYear: "2026", classId: null }
    ],
    studentFees: [
      { id: "SF001", studentId: "STU001", feeStructureId: "FEE001", amount: 350000, paid: 200000, balance: 150000, status: "PARTIAL" },
      { id: "SF002", studentId: "STU001", feeStructureId: "FEE003", amount: 45000, paid: 45000, balance: 0, status: "PAID" },
      { id: "SF003", studentId: "STU002", feeStructureId: "FEE001", amount: 350000, paid: 0, balance: 350000, status: "UNPAID" },
      { id: "SF004", studentId: "STU003", feeStructureId: "FEE001", amount: 350000, paid: 350000, balance: 0, status: "PAID" },
      { id: "SF005", studentId: "STU004", feeStructureId: "FEE001", amount: 350000, paid: 100000, balance: 250000, status: "PARTIAL" }
    ],
    payments: [
      {
        id: "PAY001",
        studentId: "STU001",
        amount: 200000,
        method: "MOBILE_MONEY",
        reference: "MM-882341",
        date: "2026-10-15",
        receivedBy: "USR005",
        note: "Term 1 partial tuition"
      },
      {
        id: "PAY002",
        studentId: "STU001",
        amount: 45000,
        method: "CASH",
        reference: "CASH-102",
        date: "2026-11-02",
        receivedBy: "USR005",
        note: "Exam fee"
      },
      {
        id: "PAY003",
        studentId: "STU003",
        amount: 350000,
        method: "BANK",
        reference: "BNK-77421",
        date: "2026-09-20",
        receivedBy: "USR005",
        note: "Full tuition Term 1"
      }
    ],
    announcements: [
      {
        id: "ANN001",
        title: "Parent–Teacher Meeting",
        message: "All parents are invited to the midterm meeting on 12 December 2026 at 09:00.",
        audience: ["PARENT", "STUDENT"],
        date: "2026-11-28",
        createdBy: "USR002",
        status: "PUBLISHED"
      },
      {
        id: "ANN002",
        title: "Annual Exam Timetable Released",
        message: "The annual examination timetable is now available on the student portal.",
        audience: ["STUDENT", "TEACHER", "PARENT"],
        date: "2026-11-30",
        createdBy: "USR002",
        status: "PUBLISHED"
      }
    ],
    timetable: [
      { day: "Monday", periods: ["Mathematics", "English", "Physics", "Break", "Kiswahili", "Biology"] },
      { day: "Tuesday", periods: ["English", "Mathematics", "Biology", "Break", "Physics", "Kiswahili"] },
      { day: "Wednesday", periods: ["Kiswahili", "Physics", "Mathematics", "Break", "English", "Biology"] },
      { day: "Thursday", periods: ["Biology", "English", "Kiswahili", "Break", "Mathematics", "Physics"] },
      { day: "Friday", periods: ["Mathematics", "Biology", "English", "Break", "Physics", "Assembly"] }
    ],
    notifications: [
      { id: "NTF001", title: "2 school registrations pending", type: "info", date: "2026-12-02", forRoles: ["SUPER_ADMIN"] },
      { id: "NTF002", title: "Results awaiting review", type: "warning", date: "2026-12-02", forRoles: ["HEAD_TEACHER"] },
      { id: "NTF003", title: "Approved results ready to publish", type: "info", date: "2026-12-02", forRoles: ["SCHOOL_ADMIN"] }
    ]
  };

  function deepClone(obj) {
    return JSON.parse(JSON.stringify(obj));
  }

  function load() {
    try {
      const raw = localStorage.getItem(STORAGE_KEY);
      if (!raw) {
        const data = deepClone(seed);
        localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
        return data;
      }
      return JSON.parse(raw);
    } catch (e) {
      return deepClone(seed);
    }
  }

  function save() {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(window.SMRS_DATA));
  }

  function reset() {
    const data = deepClone(seed);
    window.SMRS_DATA = data;
    localStorage.setItem(STORAGE_KEY, JSON.stringify(data));
    return data;
  }

  function getPrefs() {
    try {
      return JSON.parse(localStorage.getItem(PREFS_KEY) || "{}");
    } catch {
      return {};
    }
  }

  function setPrefs(partial) {
    const next = { ...getPrefs(), ...partial };
    localStorage.setItem(PREFS_KEY, JSON.stringify(next));
    return next;
  }

  function getSession() {
    try {
      return JSON.parse(localStorage.getItem(SESSION_KEY) || "null");
    } catch {
      return null;
    }
  }

  function setSession(session) {
    if (!session) localStorage.removeItem(SESSION_KEY);
    else localStorage.setItem(SESSION_KEY, JSON.stringify(session));
  }

  window.SMRS_DATA = load();
  window.SMRS_STORE = {
    save,
    reset,
    getPrefs,
    setPrefs,
    getSession,
    setSession,
    SESSION_KEY,
    PREFS_KEY,
    STORAGE_KEY
  };
})();
