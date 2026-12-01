# Removes blank jobs and extra spaces from each job description.
def clean_service_jobs(job_list):
    cleaned_jobs = []

    for job in job_list:
        cleaned_job = job.strip()
        if cleaned_job:
            cleaned_jobs.append(cleaned_job)

    return cleaned_jobs


# Changes every job description to uppercase.
def standardize_service_jobs(job_list):
    standardized_jobs = []

    for job in job_list:
        standardized_jobs.append(job.upper())

    return standardized_jobs


# Counts jobs that match the safety-critical service names.
def count_safety_critical_jobs(job_list):
    safety_critical_jobs = [
        "BRAKE PAD INSPECTION",
        "AIRBAG SCAN",
        "STEERING CHECK",
    ]
    count = 0

    for job in job_list:
        if job.strip().upper() in safety_critical_jobs:
            count += 1

    return count


# Returns only jobs whose descriptions include the word "brake".
def filter_brake_service_jobs(job_list):
    brake_jobs = []

    for job in job_list:
        if "brake" in job.lower():
            brake_jobs.append(job)

    return brake_jobs


# Returns the longest job description, or an empty string for an empty list.
def find_longest_service_job(job_list):
    if not job_list:
        return ""

    longest_job = job_list[0]
    for job in job_list[1:]:
        if len(job) > len(longest_job):
            longest_job = job

    return longest_job


# Removes duplicate descriptions while keeping the first occurrence.
def remove_duplicate_service_jobs(job_list):
    unique_jobs = []

    for job in job_list:
        is_duplicate = False
        for existing_job in unique_jobs:
            if job.strip().lower() == existing_job.strip().lower():
                is_duplicate = True
                break

        if not is_duplicate:
            unique_jobs.append(job)

    return unique_jobs


# Sorts job descriptions alphabetically without considering letter case.
def sort_service_jobs(job_list):
    return sorted(job_list, key=str.lower)


# Creates a code from the first three letters of each word in a job name.
def create_service_job_codes(job_list):
    job_codes = []

    for job in job_list:
        word_codes = []
        for word in job.split():
            word_codes.append(word[:3].upper())
        job_codes.append("-".join(word_codes))

    return job_codes
