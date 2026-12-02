package main

import "fmt"

func main() {
	// map จับคู่ชื่อกับคะแนน
	scores := map[string]int{"มะลิ": 75, "ต้น": 49}
	fmt.Println("คะแนนมะลิ:", scores["มะลิ"])

	scores["ต้น"] = 50
	scores["ฟ้า"] = 81

	// ตรวจว่ามีชื่อนี้อยู่จริงก่อนใช้คะแนน
	score, found := scores["ฟ้า"]
	fmt.Println("พบฟ้า:", found, "คะแนน:", score)
	fmt.Println("จำนวนคน:", len(scores))
}

// แบบฝึก: ลองค้นชื่อที่ไม่มีใน map แล้วดูค่า found
