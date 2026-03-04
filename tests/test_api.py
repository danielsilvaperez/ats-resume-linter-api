from fastapi.testclient import TestClient

from ats_linter.main import app

client = TestClient(app)


def test_health():
    r = client.get('/health')
    assert r.status_code == 200
    assert r.json()['status'] == 'ok'


def test_lint_returns_scores_and_gaps():
    payload = {
        'resume_text': (
            'Danny Silva\nEmail: d@x.com\nGitHub: github.com/danielsilvaperez\n'
            'Experience\n- Built API for payments handling 20k users and reduced latency by 35%.\n'
            'Projects\n- Developed trading bot with Python and Rust.\n'
            'Education\nMDC\nSkills\nPython, Rust, SQL, AWS\n' * 2
        ),
        'role_title': 'Software Engineer Intern',
        'role_description': (
            'Looking for software engineering intern with experience in python, aws, api design, '
            'testing, ci/cd, scalability, sql, distributed systems, observability and ownership.'
        ),
    }
    r = client.post('/v1/lint', json=payload)
    assert r.status_code == 200
    data = r.json()
    assert 0 <= data['overall_score'] <= 100
    assert 'missing_keywords' in data
    assert 'rewrite_suggestions' in data
