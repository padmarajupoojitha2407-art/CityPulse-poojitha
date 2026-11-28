#function - pass or fail
def check_result(name, marks):
    if marks >= 35:
        print(name, "- Pass")
    else:
        print(name, "- Fail")

check_result("Kavya", 78)
check_result("Arjun", 30)