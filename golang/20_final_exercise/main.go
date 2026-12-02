package main

import "fmt"

type Student struct {
	Name  string
	Score int
}

func (student Student) IsPassing() bool {
	return student.Score >= 50
}

func main() {
	students := []Student{
		{Name: "มะลิ", Score: 49},
		{Name: "ต้น", Score: 50},
		{Name: "ฟ้า", Score: 51},
	}

	counts := map[string]int{"ผ่าน": 0, "ไม่ผ่าน": 0}
	for _, student := range students {
		status := "ไม่ผ่าน"
		if student.IsPassing() {
			status = "ผ่าน"
		}
		counts[status]++
		fmt.Println(student.Name, student.Score, status)
	}

	fmt.Println("ผ่าน:", counts["ผ่าน"], "คน")
	fmt.Println("ไม่ผ่าน:", counts["ไม่ผ่าน"], "คน")
}

// แบบฝึก: เพิ่มนักเรียนคะแนน 40 แล้วตรวจว่าสรุปเป็นผ่าน 2 ไม่ผ่าน 2
