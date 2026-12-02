package main

import (
	"fmt"
	"time"
)

func prepare(name string, duration time.Duration, finished chan<- string) {
	time.Sleep(duration)
	finished <- name // ส่งชื่ออาหารที่ทำเสร็จไปให้ main
}

func main() {
	finished := make(chan string)

	go prepare("ข้าวผัด", 30*time.Millisecond, finished)
	go prepare("ไข่ดาว", 10*time.Millisecond, finished)
	go prepare("ต้มจืด", 20*time.Millisecond, finished)

	// รู้ว่ามี 3 งาน จึงรับค่าจาก channel 3 ครั้ง
	for i := 0; i < 3; i++ {
		name := <-finished
		fmt.Println("เสร็จแล้ว:", name)
	}
	fmt.Println("อาหารครบ 3 รายการ")
}

// แบบฝึก: เพิ่มอาหารอีกหนึ่งรายการ แล้วปรับจำนวนครั้งที่รับค่าให้ตรง
