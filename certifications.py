def get_certifications(career):

    data = {
        "Data Science": [
            "Python for Data Science",
            "Machine Learning",
            "Power BI",
            "SQL"
        ],

        "Web Development": [
            "HTML",
            "CSS",
            "JavaScript",
            "React"
        ],

        "Cyber Security": [
            "Ethical Hacking",
            "Network Security",
            "Linux Fundamentals"
        ]
    }

    return data.get(career, ["No recommendations available"])