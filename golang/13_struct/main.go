package main

import "fmt"

// struct รวมข้อมูลของนักเรียนหนึ่งคนไว้ด้วยกัน
type Student struct {
	Name  string
	Score int
}

func main() {
	student := Student{Name: "มะลิ", Score: 75}
	fmt.Println("ชื่อ:", student.Name)
	fmt.Println("คะแนน:", student.Score)

	student.Score = 80
	fmt.Println("คะแนนใหม่:", student.Score)
}

// แบบฝึก: สร้าง Student อีกคนและพิมพ์ชื่อกับคะแนน
