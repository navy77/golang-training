package main

import "fmt"

func main() {
	// [3]int เป็น array ที่มีช่องจำนวนคงที่ 3 ช่อง
	scores := [3]int{49, 50, 51}
	fmt.Println("คะแนนคนแรก:", scores[0])
	fmt.Println("จำนวนคะแนน:", len(scores))

	for index, score := range scores {
		fmt.Println("คนที่", index+1, "ได้", score)
	}
}

// แบบฝึก: เปลี่ยนคะแนนคนที่สอง แล้วดูผลลัพธ์
