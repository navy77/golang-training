package main

import (
	"fmt"
	"strconv"
)

func main() {
	name := "มะลิ"     // string เก็บข้อความ
	score := 75       // int เก็บจำนวนเต็ม
	average := 72.5  // float64 เก็บเลขทศนิยม
	passed := true    // bool เก็บจริงหรือเท็จ

	fmt.Printf("%s: %d คะแนน, เฉลี่ย %.1f, ผ่าน %t\n", name, score, average, passed)

	// ต้องแปลง int เป็น float64 ก่อนนำไปคำนวณกับเลขทศนิยม
	fmt.Println("ครึ่งหนึ่งของคะแนน:", float64(score)/2)

	// strconv แปลงตัวเลขเป็นข้อความ
	fmt.Println("คะแนนในรูปข้อความ:", strconv.Itoa(score))
}

// แบบฝึก: เปลี่ยน score เป็น 81 แล้วดูค่าครึ่งหนึ่งของคะแนน
