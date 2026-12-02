package main

import "fmt"

func main() {
	// var ระบุชนิดข้อมูลได้อย่างชัดเจน
	var name string = "มะลิ"
	var score int = 75
	var average float64 = 72.5
	var passed bool = true

	// := ให้ Go เลือกชนิดข้อมูลจากค่าที่กำหนด
	subject := "ภาษา Go"

	// const ใช้กับค่าที่ต้องการกำหนดไว้ตลอดโปรแกรม
	const passingScore = 50

	fmt.Println("ชื่อ:", name)
	fmt.Println("วิชา:", subject)
	fmt.Println("คะแนน:", score)
	fmt.Println("คะแนนเฉลี่ย:", average)
	fmt.Println("ผ่าน:", passed)
	fmt.Println("เกณฑ์ผ่าน:", passingScore)
}

// แบบฝึก: เปลี่ยนค่า name, score, average และ passed แล้วสังเกตผลลัพธ์
