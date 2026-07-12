from career_plan_agents_classic.crew import CareerPlanAgents


def run():
    print("=== กรอกข้อมูลเพื่อวิเคราะห์เส้นทางอาชีพ ===\n")

    learner_profile = input(
        "1) อธิบายโปรไฟล์ผู้เรียน (พื้นฐาน, จุดแข็ง, สิ่งที่อยากพัฒนา): "
    )
    target_career = input("2) อาชีพเป้าหมาย: ")
    self_assessment = input(
        "3) ประเมินทักษะตนเอง (เช่น Python 3/5, Git 1/5, ...): "
    )
    required_qualifications = input(
        "4) คุณสมบัติที่จำเป็นสำหรับอาชีพนี้ (คั่นด้วยคอมมา): "
    )

    inputs = {
        "learner_profile": learner_profile,
        "target_career": target_career,
        "self_assessment": self_assessment,
        "required_qualifications": required_qualifications,
    }

    print("\n=== กำลังวิเคราะห์และสร้างแผนพัฒนา... ===\n")
    result = CareerPlanAgents().crew().kickoff(inputs=inputs)
    print(result)


if __name__ == "__main__":
    run()