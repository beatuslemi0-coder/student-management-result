/* Business workflows — schools, results, attendance, fees */
(function () {
  const D = () => window.SMRS_DATA;
  const save = () => window.SMRS_STORE.save();

  function id(prefix) {
    return `${prefix}${Date.now().toString(36).toUpperCase()}${Math.floor(Math.random() * 90 + 10)}`;
  }

  function getStudent(studentId) {
    return D().students.find((s) => s.id === studentId);
  }
  function getClass(classId) {
    return D().classes.find((c) => c.id === classId);
  }
  function getSubject(subjectId) {
    return D().subjects.find((s) => s.id === subjectId);
  }
  function studentName(studentId) {
    const s = getStudent(studentId);
    return s ? `${s.firstName} ${s.lastName}` : studentId;
  }
  function grade(marks, max) {
    const pct = (marks / (max || 100)) * 100;
    if (pct >= 80) return "A";
    if (pct >= 70) return "B";
    if (pct >= 60) return "C";
    if (pct >= 50) return "D";
    return "F";
  }

  function addStudent(form) {
    const item = {
      id: id("STU"),
      firstName: form.firstName,
      lastName: form.lastName,
      admissionNo: form.admissionNo || `MWG/2026/${Math.floor(Math.random() * 900 + 100)}`,
      classId: form.classId,
      gender: form.gender || "M",
      dob: form.dob || "",
      parentId: form.parentId || null,
      status: "ACTIVE",
      schoolId: "SCH001"
    };
    D().students.unshift(item);
    save();
    return item;
  }

  function addTeacher(form) {
    const item = {
      id: id("TCH"),
      name: form.name,
      email: form.email,
      phone: form.phone || "",
      subjects: form.subjects ? [].concat(form.subjects) : [],
      classes: form.classes ? [].concat(form.classes) : [],
      status: "ACTIVE"
    };
    D().teachers.unshift(item);
    save();
    return item;
  }

  function recordPayment(form) {
    const studentId = form.studentId;
    const amount = Number(form.amount);
    if (!studentId || !(amount > 0)) throw new Error("Valid student and amount are required.");
    const payment = {
      id: id("PAY"),
      studentId,
      amount,
      method: form.method || "CASH",
      reference: form.reference || id("REF"),
      date: form.date || new Date().toISOString().slice(0, 10),
      receivedBy: "USR005",
      note: form.note || ""
    };
    D().payments.unshift(payment);

    // Apply to student fee balances (oldest unpaid first)
    let remaining = amount;
    const fees = D().studentFees.filter((f) => f.studentId === studentId && f.balance > 0);
    for (const fee of fees) {
      if (remaining <= 0) break;
      const apply = Math.min(fee.balance, remaining);
      fee.paid += apply;
      fee.balance -= apply;
      remaining -= apply;
      fee.status = fee.balance === 0 ? "PAID" : "PARTIAL";
    }
    save();
    return payment;
  }

  function submitResult(form) {
    const marks = Number(form.marks);
    const maxMarks = Number(form.maxMarks || 100);
    if (!form.studentId || !form.subjectId || !form.examinationId) {
      throw new Error("Student, subject and examination are required.");
    }
    if (Number.isNaN(marks) || marks < 0 || marks > maxMarks) {
      throw new Error("Marks must be between 0 and maximum marks.");
    }
    const result = {
      id: id("RES"),
      examinationId: form.examinationId,
      studentId: form.studentId,
      subjectId: form.subjectId,
      marks,
      maxMarks,
      status: "SUBMITTED",
      teacherId: "TCH001",
      reviewedBy: null,
      remarks: form.remarks || "Submitted for review."
    };
    D().results.unshift(result);
    save();
    return result;
  }

  function reviewResult(resultId, decision, note) {
    const result = D().results.find((r) => r.id === resultId);
    if (!result) throw new Error("Result record not found.");
    if (result.status !== "SUBMITTED") throw new Error("Only submitted results can be reviewed.");
    if (decision === "RETURNED" && !String(note || "").trim()) {
      throw new Error("Please provide a correction note before returning results.");
    }
    result.status = decision;
    result.reviewedBy = "USR003";
    result.remarks = note || "Reviewed and approved.";
    save();
    return result;
  }

  function publishResults(examId) {
    const ready = D().results.filter((r) => r.examinationId === examId && r.status === "APPROVED");
    if (!ready.length) throw new Error("There are no approved results ready to publish for this examination.");
    ready.forEach((r) => {
      r.status = "PUBLISHED";
    });
    save();
    return ready.length;
  }

  function schoolDecision(registrationId, decision) {
    const reg = D().schoolRegistrations.find((r) => r.id === registrationId);
    if (!reg) throw new Error("Registration not found.");
    if (reg.status !== "PENDING") throw new Error("This registration has already been processed.");
    reg.status = decision;
    if (decision === "APPROVED") {
      const newId = id("SCH");
      D().schools.push({
        id: newId,
        name: reg.schoolName,
        code: `NEW${D().schools.length + 1}`,
        type: reg.schoolType,
        region: reg.region,
        district: reg.district,
        address: `${reg.district}, ${reg.region}`,
        phone: reg.phone,
        email: reg.email,
        status: "ACTIVE",
        registrationDate: reg.submittedDate,
        studentCount: 0,
        teacherCount: 0
      });
    }
    save();
    return reg;
  }

  function submitSchoolRegistration(form) {
    const item = {
      id: id("REG"),
      schoolName: form.schoolName,
      schoolType: form.schoolType || "SECONDARY",
      region: form.region,
      district: form.district,
      contactPerson: form.contactPerson,
      email: form.email,
      phone: form.phone,
      submittedDate: new Date().toISOString().slice(0, 10),
      status: "PENDING"
    };
    D().schoolRegistrations.unshift(item);
    save();
    return item;
  }

  function markAttendance(studentId, status) {
    const today = new Date().toISOString().slice(0, 10);
    let record = D().attendance.find((a) => a.studentId === studentId && a.date === today);
    if (!record) {
      const s = getStudent(studentId);
      record = {
        id: id("ATT"),
        studentId,
        classId: (s && s.classId) || "",
        date: today,
        markedBy: "TCH001"
      };
      D().attendance.unshift(record);
    }
    record.status = status;
    save();
    return record;
  }

  function addAnnouncement(form) {
    const item = {
      id: id("ANN"),
      title: form.title,
      message: form.message,
      audience: form.audience || ["STUDENT", "PARENT"],
      date: new Date().toISOString().slice(0, 10),
      createdBy: "USR002",
      status: "PUBLISHED"
    };
    D().announcements.unshift(item);
    save();
    return item;
  }

  window.SMRS_WORKFLOWS = {
    addStudent,
    addTeacher,
    recordPayment,
    submitResult,
    reviewResult,
    publishResults,
    schoolDecision,
    submitSchoolRegistration,
    markAttendance,
    addAnnouncement,
    getStudent,
    getClass,
    getSubject,
    studentName,
    grade,
    id
  };
})();
