def input_student():
    student=[]
    while True:
        name=input("enter the student name(or type 'done' to finsh):")
        if name.lower()=="done":
            break
        try:
            mark=float(input(f"enter the marks for{name}:"))
            student.append({"name":name,"marks":mark})
        except ValueError:
            print("please print the valied number for marks.")
            return student
        def summary_report(student):
            if not student:
                print("\n no student data avaliable")
            return
        total_student=len(student)
        total_marks=sum(s["marks"]for s in student)
        avg_marks=total_marks/total_student
        topper=max(student,key=lambda x:x["marks"])
        lowest=min(student,key=lambda x:x["marks"]) 
        print("\n___STUDENT GRAD REPORET___")
        print(f"total student:{total_student}")
        print(f"average marks:{average_marks:2f}")
        print(f"topper:{topper['name']}({topper['marks']})")
        print(f"lower:{lower['name']}({lower['marks']})")
        print("\n individual record:")
        for s in student:
            print(f"{s['name']}  {s('marks')}")
            def main():
                print("=== student grad report ===")
                student=input_student()
                summary_report(student)
           if__name__=="__main__":
               main() 
      
                