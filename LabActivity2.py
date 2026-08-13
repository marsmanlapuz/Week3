def check_fast_lane(time_remaining, item_count, has_pass):
   
    if has_pass:
        return "Fast lane approved"
    #
    elif time_remaining < 10 and item_count <= 3:
        return "Fast lane approved"
    
    else:
        return f"Use regular line (You have {time_remaining} minutes left)"

queue_list = [
    {"name": "Marco", "time_remaining": 8, "item_count": 2, "has_pass": False},
    {"name": "Diane", "time_remaining": 15, "item_count": 1, "has_pass": False},
    {"name": "Kyle", "time_remaining": 5, "item_count": 6, "has_pass": False},
    {"name": "Ella", "time_remaining": 20, "item_count": 5, "has_pass": True},
]

approved_fast_lane_count = 0

print("=== Cafeteria Fast Lane Queue Evaluation ===\n")


for student in queue_list:
    student_name = student["name"]
    result = check_fast_lane(
        student["time_remaining"], 
        student["item_count"], 
        student["has_pass"]
    )
    
    print(f"{student_name}: {result}")
    

    if "Fast lane approved" in result:
        approved_fast_lane_count += 1

print(f"Total students approved for Fast Lane: {approved_fast_lane_count}")




# ==========================================
# CAMPUS INCIDENT REPORT MANAGEMENT SYSTEM
# ==========================================

def display_menu():
    print("\n=== STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")
    print("1. Submit a new report")
    print("2. Review all submitted reports")
    print("3. Update report status")
    print("4. Count reports by status")
    print("5. Exit")

def submit_report():
    print("\n=== SUBMIT NEW REPORT ===")
    reporter_name = input("Enter reporter name: ")
    incident_type = input("Enter incident type (lost id / room issue / lab equipment damage / bulleying): ").strip().lower()
    priority = input("Enter priority (low / medium / high): ").strip().lower()
    description = input("Enter incident description: ")
    evidence = input("Is there evidence attached? (yes/no): ").strip().lower()

    # RULES implementation for initial status upon submission
    valid_types = ["lost id", "room issue", "lab equipment damage", "bullying"]
    
    if incident_type not in valid_types:
        status = "Rejected"
    elif len(description.strip()) < 10:  # Rule: if description is too short
        status = "Revision"
    elif priority == "high" and evidence == "yes":
        status = "For Review"
    else:
        status = "On Progress"

    # ACTIONS: Creating the report dictionary and adding it to our state list
    report = {
        "id": len(reports_list) + 1,
        "reporter_name": reporter_name,
        "incident_type": incident_type,
        "priority": priority,
        "description": description,
        "evidence": evidence,
        "status": status
    }

    reports_list.append(report)
    print("\nReport submitted successfully.")
    print(f"Assigned Report ID: {report['id']}")
    print(f"Current Status: {status}")

def review_reports():
    print("\n=== REVIEW ALL SUBMITTED REPORTS ===")
    if not reports_list:
        print("No reports found.")
        return

    for report in reports_list:
        print("-" * 40)
        print(f"Report ID: {report['id']}")
        print(f"Reporter Name: {report['reporter_name']}")
        print(f"Incident Type: {report['incident_type']}")
        print(f"Priority: {report['priority']}")
        print(f"Description: {report['description']}")
        print(f"Evidence Attached: {report['evidence']}")
        print(f"Current Status: {report['status']}")
    print("-" * 40)

def update_status():
    print("\n=== UPDATE REPORT STATUS ===")
    if not reports_list:
        print("No reports available to update.")
        return

    try:
        report_id = int(input("Enter Report ID to update: "))
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return

    target_report = None
    for report in reports_list:
        if report['id'] == report_id:
            target_report = report
            break

    if target_report:
        print(f"Current Status for ID {report_id}: {target_report['status']}")
        print("Available statuses to manually change: On Progress, For Review, Completed, Rejected, Revision")
        new_status = input("Enter new status: ").strip()
        
        # ACTIONS: Manually changing state/status
        target_report['status'] = new_status
        print(f"Report ID {report_id} status successfully updated to '{new_status}'.")
    else:
        print("Report ID not found.")

def count_reports_by_status():
    print("\n=== COUNT REPORTS BY STATUS ===")
    if not reports_list:
        print("No reports available.")
        return

    status_counts = {}
    for report in reports_list:
        status = report['status']
        status_counts[status] = status_counts.get(status, 0) + 1

    for status, count in status_counts.items():
        print(f"{status}: {count}")

def main():
    while True:
        display_menu()
        choice = input("Enter your choice: ").strip()

        if choice == '1':
            submit_report()
        elif choice == '2':
            review_reports()
        elif choice == '3':
            update_status()
        elif choice == '4':
            count_reports_by_status()
        elif choice == '5':
            print("Exiting program. Thank you!")
            break
        else:
            print("Invalid choice. Please choose between 1 and 5.")

if __name__ == "__main__":
    main()

