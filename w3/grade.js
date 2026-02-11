function calculateGrade() {
    var studentName = document.getElementById("studentName").value;
    var score1 = document.getElementById("score1").value;
    var score2 = document.getElementById("score2").value;
    var result = document.getElementById("result");
    

    // ตรวจสอบว่ากรอกชื่อและคะแนนหรือยัง
    if (studentName === "") {
        alert("กรุณากรอกชื่อนักศึกษา");
        return;
    }

    if (score1 === "") {
        alert("กรุณากรอกคะแนน");
        return;
    }
    if (score2 === "") {
        alert("กรุณากรอกคะแนน");
        return;
    }

    // แปลงคะแนนเป็นตัวเลข
    score1 = parseFloat(score1);
    score2 = parseFloat(score2);
    var score = score1 + score2;

    // ตรวจสอบว่าคะแนนอยู่ในช่วงที่ถูกต้องหรือไม่
    if (isNaN(score1) || score1 < 0 || score1 > 60) {
        alert("กรุณากรอกคะแนนให้ถูกต้อง (0-60)");
        return;
    }
    if (isNaN(score2) || score2 < 0 || score2 > 40) {
        alert("กรุณากรอกคะแนนให้ถูกต้อง (0-40)");
        return;
    }
    

    // กำหนดเกณฑ์การให้เกรด
    var grade = "";
    if (score >= 80) {
        grade = "A";
    } else if (score >= 70) {
        grade = "B";
    } else if (score >= 60) {
        grade = "C";
    } else if (score >= 50) {
        grade = "D";
    } else {
        grade = "F";
    }

    // แสดงผลลัพธ์
    result.innerHTML = "ชื่อนักศึกษา: " + studentName + "<br>คะแนนที่ได้: " + score + "<br>เกรด: " + grade;
}

function resetForm() {
    // ล้างข้อมูลในฟอร์ม
    document.getElementById("gradeForm").reset();

    // ล้างผลลัพธ์ที่แสดงอยู่
    document.getElementById("result").innerHTML = "";
}