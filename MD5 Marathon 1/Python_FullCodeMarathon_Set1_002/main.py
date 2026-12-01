from Service_Job_Function import (
    clean_service_jobs,
    count_safety_critical_jobs,
    create_service_job_codes,
    filter_brake_service_jobs,
    find_longest_service_job,
    remove_duplicate_service_jobs,
    sort_service_jobs,
    standardize_service_jobs,
)


while True:
    print("\n===== SERVICE JOB MANAGER =====")
    print("1. Clean service jobs")
    print("2. Standardize service jobs")
    print("3. Count safety-critical jobs")
    print("4. Filter brake service jobs")
    print("5. Find the longest service job")
    print("6. Remove duplicate service jobs")
    print("7. Sort service jobs")
    print("8. Create service job codes")
    print("0. Exit")

    choice = input("Enter your choice: ").strip()
    if choice == "0":
        print("Program terminates successfully.")
        break
    elif choice in ("1", "2", "3", "4", "5", "6", "7", "8"):
        while True:
            user_input = input(
                "Enter service job descriptions separated by commas "
                "(maximum 40 characters each): "
            )
            job_list = [job.strip() for job in user_input.split(",")]

            if all(len(job) <= 40 for job in job_list):
                break

            print("Each service job description must be 40 characters or fewer.")

        if choice == "1":
            result = clean_service_jobs(job_list)
        elif choice == "2":
            result = standardize_service_jobs(job_list)
        elif choice == "3":
            result = count_safety_critical_jobs(job_list)
        elif choice == "4":
            result = filter_brake_service_jobs(job_list)
        elif choice == "5":
            result = find_longest_service_job(job_list)
        elif choice == "6":
            result = remove_duplicate_service_jobs(job_list)
        elif choice == "7":
            result = sort_service_jobs(job_list)
        else:
            result = create_service_job_codes(job_list)

        print("Result:", result)
    else:
        print("Invalid choice. Please try again.")
