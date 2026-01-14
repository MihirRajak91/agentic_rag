from workflow_planner.extraction.markdown_parser import extract_sections


def test_extract_sections_empty():
    assert extract_sections("no headers") == []


def test_extract_sections_headers():
    md = "# One\nBody\n\n# Two\nMore"
    sections = extract_sections(md)
    assert len(sections) == 2
    assert sections[0].title == "One"
