package main

import "fmt"

func main() {
	day := "จันทร์"

	switch day {
	case "เสาร์", "อาทิตย์":
		fmt.Println("วันหยุด")
	case "จันทร์":
		fmt.Println("เริ่มสัปดาห์ใหม่")
	default:
		fmt.Println("วันทำงาน")
	}
}

// แบบฝึก: เปลี่ยน day เป็น "อาทิตย์" และ "พุธ" แล้วทำนายผลก่อนรัน
