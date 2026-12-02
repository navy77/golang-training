package main

import "fmt"

type Student struct {
	Name  string
	Score int
}

// *Student ทำให้ method เปลี่ยนข้อมูลของตัวเดิมได้
func (student *Student) AddPoints(points int) {
	student.Score += points
}

func main() {
	student := Student{Name: "มะลิ", Score: 45}
	student.AddPoints(5)
	fmt.Println(student.Name, "ได้", student.Score, "คะแนน")
}

// แบบฝึก: เปลี่ยนคะแนนเริ่มต้นหรือคะแนนที่เพิ่ม แล้วดูผล
