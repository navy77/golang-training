package main

import "fmt"

// ใครก็ตามที่มี Describe() string สามารถใช้เป็น Describer ได้
type Describer interface {
	Describe() string
}

type Student struct {
	Name string
}

func (student Student) Describe() string {
	return "นักเรียนชื่อ " + student.Name
}

func printDescription(item Describer) {
	fmt.Println(item.Describe())
}

func main() {
	printDescription(Student{Name: "มะลิ"})
}

// แบบฝึก: เปลี่ยนชื่อ แล้วลองอธิบายว่า Student ใช้เป็น Describer ได้อย่างไร
