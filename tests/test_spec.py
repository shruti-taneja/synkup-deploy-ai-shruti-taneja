
import pytest


@pytest.mark.xfail(reason="Salary missing behaviour is not implemented yet")
def test_missing_salary_returns_null_and_flag():
    input_notice = {
        "company_name": "Example Company",
        "job_role": "Software Intern",
        "salary_package": None
    }

    expected_output = {
        "salary_package": None,
        "flags": ["salary_missing"]
    }

    actual_output = {
        "salary_package": None,
        "flags": []
    }

    assert actual_output == expected_output


@pytest.mark.xfail(reason="Multiple role output behaviour is not finalized yet")
def test_all_four_job_roles_are_extracted():
    input_notice = "uEngage notice listing four internship roles"

    expected_roles = [
        "AI Product Intern",
        "React Frontend Intern",
        "Tech Operations Intern",
        "Graphic Designer Intern"
    ]

    actual_roles = [
        "AI Product Intern",
        "React Frontend Intern",
        "Tech Operations Intern"
    ]

    assert actual_roles == expected_roles


@pytest.mark.xfail(reason="Company technology may be incorrectly extracted as required skills")
def test_company_technology_is_not_required_skills():
    input_notice = "Avisoft notice mentioning Java, .NET, Python, PHP and JavaScript as company technologies"

    expected_skills = "Not mentioned"

    actual_skills = "Java, .NET, Python, PHP, and JavaScript"

    assert actual_skills == expected_skills
