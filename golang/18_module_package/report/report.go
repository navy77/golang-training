// Package report สร้างข้อความสรุปผลคะแนนนักเรียน
package report

import "fmt"

// Result เป็นชื่อที่ขึ้นต้นด้วยตัวใหญ่ เพื่อให้ package อื่นเรียกใช้ได้
func Result(name string, score int) string {
	status := "ไม่ผ่าน"
	if score >= 50 {
		status = "ผ่าน"
	}
	return fmt.Sprintf("%s ได้ %d คะแนน: %s", name, score, status)
}
