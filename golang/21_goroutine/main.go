package main

import (
	"fmt"
	"sync"
	"time"
)

func prepare(name string, duration time.Duration, jobs *sync.WaitGroup) {
	defer jobs.Done()    // แจ้งว่างานนี้เสร็จ แม้ฟังก์ชันจะจบก่อนกำหนด
	time.Sleep(duration) // จำลองเวลาเตรียมอาหาร
	fmt.Println("เสร็จแล้ว:", name)
}

func main() {
	var jobs sync.WaitGroup

	// Add ก่อนเริ่ม goroutine เพื่อให้ Wait รู้ว่ามีงานทั้งหมดกี่งาน
	jobs.Add(3)
	go prepare("ข้าวผัด", 30*time.Millisecond, &jobs)
	go prepare("ไข่ดาว", 10*time.Millisecond, &jobs)
	go prepare("ต้มจืด", 20*time.Millisecond, &jobs)

	jobs.Wait() // รอให้งานทั้งสามเสร็จก่อนจบ main
	fmt.Println("อาหารครบ 3 รายการ")
}

// แบบฝึก: เพิ่มอาหารอีกหนึ่งรายการ แล้วปรับจำนวนใน Add ให้ตรง
