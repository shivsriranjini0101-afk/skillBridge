def calculate_job_readiness(skills_count, certificates_count, projects_count):

    score = (skills_count * 10) + (certificates_count * 15) + (projects_count * 20)

    if score > 100:
        score = 100

    return score


def get_placement_tips(score):

    if score >= 80:
        return [
            "Apply for internships immediately.",
            "Create a strong LinkedIn profile.",
            "Start attending interviews.",
            "Build an online portfolio."
        ]

    elif score >= 60:
        return [
            "Complete one more certification.",
            "Build two mini projects.",
            "Practice aptitude and coding questions.",
            "Improve communication skills."
        ]

    else:
        return [
            "Learn fundamental skills first.",
            "Complete free online courses.",
            "Work on beginner projects.",
            "Get at least one certification."
        ]


def get_skill_gap(career, skills):

    required_skills = {

        "AI Engineer": [
            "Python",
            "Machine Learning",
            "Data Structures",
            "Deep Learning"
        ],

        "Web Developer": [
            "HTML",
            "CSS",
            "JavaScript",
            "React"
        ],

        "Data Scientist": [
            "Python",
            "SQL",
            "Pandas",
            "Statistics"
        ]
    }

    required = required_skills.get(career, [])

    missing = []

    for skill in required:
        if skill not in skills:
            missing.append(skill)

    return missing


def recommend_career(skills):

    if "Machine Learning" in skills or "Python" in skills:
        return "AI Engineer"

    elif "HTML" in skills and "JavaScript" in skills:
        return "Web Developer"

    elif "SQL" in skills or "Pandas" in skills:
        return "Data Scientist"

    else:
        return "General IT Career"


def quick_resume_text(name, department, career, skills):

    resume = f"""
NAME: {name}

DEPARTMENT: {department}

CAREER GOAL: {career}

SKILLS:
{', '.join(skills)}

OBJECTIVE:
Passionate student seeking opportunities to build practical experience and contribute to the technology industry.
"""

    return resume