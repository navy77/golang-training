package main

import "fmt"

type Student struct {
	Name  string
	Score int
}

// Method คือฟังก์ชันที่ผูกกับชนิดข้อมูล Student
func (student Student) IsPassing() bool {
	return student.Score >= 50
}

func main() {
	student := Student{Name: "มะลิ", Score: 40}
	fmt.Println(student.Name, "ผ่าน:", student.IsPassing())
}

// แบบฝึก: เปลี่ยน Score เป็น 49 แล้วดูผล
