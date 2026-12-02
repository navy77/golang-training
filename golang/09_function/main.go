package main

import "fmt"

// ฟังก์ชันรับคะแนน และคืนค่าจริงเมื่อผ่านเกณฑ์
func isPassing(score int) bool {
	return score >= 50
}

func main() {
	score := 49
	fmt.Println("คะแนน:", score)
	fmt.Println("ผ่าน:", isPassing(score))
}

// แบบฝึก: ลองส่งค่า 50 และ 51 เข้า isPassing
