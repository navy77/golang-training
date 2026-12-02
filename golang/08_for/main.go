package main

import "fmt"

func main() {
	total := 0

	// เริ่มที่ 1 ทำซ้ำขณะ i ไม่เกิน 5 และเพิ่ม i ทีละ 1
	for i := 1; i <= 5; i++ {
		fmt.Println("รอบที่", i)
		total += i
	}

	fmt.Println("ผลรวม 1 ถึง 5:", total)
}

// แบบฝึก: เปลี่ยนให้บวกตั้งแต่ 1 ถึง 10 แล้วตรวจผลรวม
