package main

import "fmt"

func main() {
	name := "มะลิ"
	score := 50

	// คะแนนตั้งแต่ 50 ขึ้นไปถือว่าผ่าน
	if score >= 50 {
		fmt.Println(name, "ผ่าน", score, "คะแนน")
	} else {
		fmt.Println(name, "ไม่ผ่าน", score, "คะแนน")
	}
}

// แบบฝึก: ลองเปลี่ยน score เป็น 49, 50 และ 51 แล้วดูผลลัพธ์
