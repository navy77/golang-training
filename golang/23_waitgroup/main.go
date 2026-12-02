package main

import (
	"fmt"
	"sync"
	"time"
)

type Dish struct {
	Name     string
	Duration time.Duration
}

func prepare(dish Dish, finished chan<- string, jobs *sync.WaitGroup) {
	defer jobs.Done()
	time.Sleep(dish.Duration)
	finished <- dish.Name
}

func main() {
	dishes := []Dish{
		{Name: "ข้าวผัด", Duration: 30 * time.Millisecond},
		{Name: "ไข่ดาว", Duration: 10 * time.Millisecond},
		{Name: "ต้มจืด", Duration: 20 * time.Millisecond},
	}

	finished := make(chan string)
	var jobs sync.WaitGroup

	for _, dish := range dishes {
		jobs.Add(1)
		go prepare(dish, finished, &jobs)
	}

	// ปิด channel เมื่อทุกงานส่งผลเสร็จแล้ว
	go func() {
		jobs.Wait()
		close(finished)
	}()

	count := 0
	for name := range finished { // หยุดเองเมื่อ channel ถูกปิด
		fmt.Println("เสร็จแล้ว:", name)
		count++
	}
	fmt.Println("อาหารครบ", count, "รายการ")
}

// แบบฝึก: เพิ่มหรือลบอาหารใน dishes แล้วดูว่าจำนวนสรุปเปลี่ยนตาม
