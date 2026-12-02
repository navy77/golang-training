package main

import (
	"errors"
	"fmt"
)

// คืน error เมื่อคะแนนอยู่นอกช่วงที่รับได้
func grade(score int) (string, error) {
	if score < 0 || score > 100 {
		return "", errors.New("คะแนนต้องอยู่ระหว่าง 0 ถึง 100")
	}
	if score >= 50 {
		return "ผ่าน", nil
	}
	return "ไม่ผ่าน", nil
}

func main() {
	result, err := grade(120)
	if err != nil {
		fmt.Println("ข้อผิดพลาด:", err)
		return
	}
	fmt.Println("ผล:", result)
}

// แบบฝึก: ลองคะแนน -1, 49, 50 และ 100
