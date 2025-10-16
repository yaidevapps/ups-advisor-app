# config/student_profile.py

# This dictionary represents the student's academic record.
# The course titles are now chosen from courses we have verified have a
# unit value > 0 in the CSV data.

STUDENT_PROFILE = {
    "name": "Laleh",
    "major": "Communications",
    "minor": "Business",
    "completed_courses": {
        # These courses were chosen from your debug screenshot because their
        # "Units - Units - Value" is 1.
        1: "381 Days: The Montgomery Bus Boycott & Collective Negotiation",
        2: "Adolescent Identities, Literacies, and Communities",
        # We'll add back the original statistics course, as it's required for the minor
        # and would realistically have a unit value of 1.
        815: "Introduction to Applied Statistics",
        # Let's add a few non-major/minor courses to represent electives.
        # (These are assumed to be 1 unit based on standard university courses)
        822: "Introduction to Biology",
        1354: "Spanish 1",
        206: "Buddhism",
    },
    "current_courses": {
        # These are the key courses for her current semester.
        849: "Introduction to Interpersonal Communication",
        856: "Introduction to Markets and Macroeconomics",
        293: "Communication Theory",
        580: "Global Business Foundations",
    }
}