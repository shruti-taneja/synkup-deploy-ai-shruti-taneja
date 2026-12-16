# Field-Level Extraction Decisions

| Field | Rule | Model choice | Why |
|---|---|---|---|
| company_name | Extract the company name from the notice. | Small | Usually directly mentioned. |
| job_role | Extract the main job title. | Small | Easy to identify. |
| minimum_cgpa | Extract the minimum CGPA and keep decimal values like 8.25. | Small + Python | Python helps avoid decimal errors. |
| salary_package | Extract the offered salary or CTC; if missing, return null. | Large | Salary details can be confusing. |
| application_deadline | Extract the last date to apply. | Small | Usually clearly mentioned. |
| eligibility_and_qualifications | Extract required degrees, marks, backlogs and other conditions. | Large | There may be many conditions. |
| job_location | Extract the city or location of the job. | Small | Usually directly mentioned. |
| required_skills | Extract the skills required for the job. | Large | Skills may appear in different sections. |
| training_stipend | Extract the training stipend separately from salary. | Small | Stipend and salary are different. |
| salary_missing | Set true if salary_package is null; otherwise false. | Python | It can be checked automatically. |

**General rule:** Never guess missing information. Extract one main job role per notice.