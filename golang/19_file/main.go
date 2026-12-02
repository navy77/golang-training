package main

import (
	"fmt"
	"os"
)

func main() {
	// เขียนไฟล์ชั่วคราว แล้วลบเมื่อโปรแกรมจบ
	file, err := os.CreateTemp("", "go-course-*.txt")
	if err != nil {
		fmt.Println("สร้างไฟล์ไม่สำเร็จ:", err)
		return
	}
	defer os.Remove(file.Name())

	_, err = file.WriteString("มะลิ,75\n")
	if err != nil {
		file.Close()
		fmt.Println("เขียนไฟล์ไม่สำเร็จ:", err)
		return
	}
	if err := file.Close(); err != nil {
		fmt.Println("ปิดไฟล์ไม่สำเร็จ:", err)
		return
	}

	content, err := os.ReadFile(file.Name())
	if err != nil {
		fmt.Println("อ่านไฟล์ไม่สำเร็จ:", err)
		return
	}
	fmt.Print(string(content))
}

// แบบฝึก: เปลี่ยนข้อความที่เขียนลงไฟล์ แล้วดูข้อความที่อ่านกลับมา
