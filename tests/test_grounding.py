from src.extract import keep_source_supported_skills


def test_required_skills_excludes_unsupported_objection_handling():

    source_text = """
    Eligible Streams:
    A strong passion for communication,
    consultative selling, and business development.

    Core Roles & Responsibilities:
    Manage objections.
    """

    result = keep_source_supported_skills(
        "Communication, consultative selling, business development, objection handling",
        source_text
    )

    assert result == (
        "Communication, consultative selling, business development"
    )
