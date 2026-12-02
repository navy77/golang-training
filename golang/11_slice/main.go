package main

import "fmt"

func main() {
	// []int เป็น slice ที่เพิ่มสมาชิกได้
	scores := []int{49, 50, 51}
	scores = append(scores, 40)

	fmt.Println("คะแนนทั้งหมด:", scores)
	fmt.Println("จำนวนคน:", len(scores))
	for _, score := range scores {
		fmt.Println("คะแนน:", score)
	}
}

// แบบฝึก: เพิ่มคะแนนอีกหนึ่งค่า แล้วดูจำนวนคน
