package main

import "fmt"

func main() {
	score := 47
	bonus := 5

	// คำนวณด้วย + - * / และ %
	fmt.Println("คะแนนรวม:", score+bonus)
	fmt.Println("คะแนนที่ขาดจาก 50:", 50-score)
	fmt.Println("โบนัสสองเท่า:", bonus*2)
	fmt.Println("หาร 2 แบบจำนวนเต็ม:", score/2)
	fmt.Println("เศษจากการหาร 2:", score%2)

	// การเปรียบเทียบให้ผลเป็น bool
	fmt.Println("ผ่านเกณฑ์:", score+bonus >= 50)
	fmt.Println("ได้คะแนนเต็ม:", score == 100)

	// && คือ และ, || คือ หรือ, ! คือ กลับค่าจริง/เท็จ
	fmt.Println("ผ่านและมีโบนัส:", score+bonus >= 50 && bonus > 0)
	fmt.Println("ผ่านหรือมีโบนัส:", score >= 50 || bonus > 0)
	fmt.Println("ยังไม่ผ่าน:", !(score+bonus >= 50))

	// กำหนดค่าแบบย่อและใช้วงเล็บบอกลำดับการคำนวณ
	score += bonus
	fmt.Println("คะแนนหลังเพิ่มโบนัส:", score)
	fmt.Println("สองเท่าของคะแนนรวม:", (score+bonus)*2)
}

// แบบฝึก: เปลี่ยน score เป็น 44 แล้วทำนายผลผ่านเกณฑ์ก่อนรัน
