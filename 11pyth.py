def input_students():
    student=[]
    while True:
        name=input("enter student name (or type 'done'to finish):")
        if name.lower=="done":
            break
        try:
            marks=float(input(f"enter marks for(name):"))
            student.append({"name":name,"marks":marks})
        except valueerror:
            print("please enter a valid number for marks.") 
            return srudents
        def summery_report (students):
            if not students :
            print("\n No student data availabel.")
            return
        total_student=len(student)
        total_marks=sum(s["mark"]for S in students)
        avg_marks=total_marks/total_student
        topper=max(student,key=lambda x:x["marks"])
        lowest=min(student,key=lambda x:x["marks"])
        print("\n---STUDENT GRADE---")
        print(f"Total students:{total_students}")
        print(f"Average marks:{avg_marks:2f}")
        print(f"topper:{topper['name']}({topper['marks']})")
        print(f"lowest scorer:{lowest['name']}({topper['marks']})")
        print("\n individual record:")
        for s in students:
            print(f"{s['name']}  {s['mark']}")
            
        def main():
            print("===student grade tracker===")
            students=input_students()
            summary_report(students)
        if__name__=="__main__":
            main()
        