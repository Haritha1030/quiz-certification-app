import streamlit as st
from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import datetime
import io

# === QUIZ QUESTIONS ===
QUIZ_TOPICS = {
    "Python": [
        {"q": "Which keyword is used to define a function in Python?", "options": ["func", "def", "lambda", "define"], "answer": "def"},
        {"q": "Which data type is immutable in Python?", "options": ["List", "Dictionary", "Tuple", "Set"], "answer": "Tuple"},
        {"q": "What is the correct file extension for Python files?", "options": [".pt", ".py", ".python", ".p"], "answer": ".py"},
        {"q": "Which function is used to get user input in Python?", "options": ["scan()", "input()", "read()", "get()"], "answer": "input()"},
        {"q": "What is the output of len('Hello')?", "options": ["4", "5", "6", "Error"], "answer": "5"},
        {"q": "Which method adds an element to a list?", "options": ["append()", "add()", "insert()", "push()"], "answer": "append()"},
        {"q": "Which statement is used to handle exceptions in Python?", "options": ["try-except", "catch", "handle", "trap"], "answer": "try-except"},
        {"q": "Which of the following is a Python loop keyword?", "options": ["iterate", "for", "repeat", "next"], "answer": "for"},
        {"q": "Which data type stores key-value pairs?", "options": ["List", "Tuple", "Dictionary", "Set"], "answer": "Dictionary"},
        {"q": "What does the 'break' statement do?", "options": ["Skips iteration", "Stops loop", "Restarts loop", "Ends program"], "answer": "Stops loop"}
    ],

    "Power BI": [
        {"q": "Which language is used for creating measures in Power BI?", "options": ["SQL", "M", "DAX", "R"], "answer": "DAX"},
        {"q": "Power Query is primarily used for:", "options": ["Data cleaning", "Visualization", "Modeling", "Storage"], "answer": "Data cleaning"},
        {"q": "Which file extension is used to save Power BI Desktop reports?", "options": [".pbi", ".pbix", ".pbit", ".xlsx"], "answer": ".pbix"},
        {"q": "Which view is used to design dashboards?", "options": ["Data view", "Report view", "Model view", "Dashboard view"], "answer": "Report view"},
        {"q": "Which Power BI component is used to publish reports?", "options": ["Power BI Desktop", "Power BI Service", "Power Query", "Power Pivot"], "answer": "Power BI Service"},
        {"q": "What is the default data refresh rate in Power BI Service for Pro users?", "options": ["1", "4", "8", "48"], "answer": "8"},
        {"q": "Which connector is used to import data from Excel?", "options": ["OLE DB", "ODBC", "Excel Workbook", "Text/CSV"], "answer": "Excel Workbook"},
        {"q": "Which DAX function is used to calculate year-to-date totals?", "options": ["TOTALYTD", "YTD", "SUMYTD", "CUMULATE"], "answer": "TOTALYTD"},
        {"q": "Which chart type is best for showing parts of a whole?", "options": ["Bar Chart", "Pie Chart", "Line Chart", "Scatter Plot"], "answer": "Pie Chart"},
        {"q": "What feature allows you to create custom dashboards from multiple reports?", "options": ["Workspace", "App", "Dataset", "Tile"], "answer": "App"}
    ],

    "Excel": [
        {"q": "Which symbol starts a formula in Excel?", "options": ["=", "+", "-", "*"], "answer": "="},
        {"q": "Which function returns the average of a range?", "options": ["COUNT()", "SUM()", "AVERAGE()", "MEAN()"], "answer": "AVERAGE()"},
        {"q": "Which shortcut creates a new workbook?", "options": ["Ctrl + N", "Ctrl + W", "Ctrl + O", "Ctrl + S"], "answer": "Ctrl + N"},
        {"q": "Which chart type is best for showing trends over time?", "options": ["Pie", "Bar", "Line", "Column"], "answer": "Line"},
        {"q": "Which Excel function counts only numeric cells?", "options": ["COUNTA()", "COUNT()", "COUNTIF()", "COUNTBLANK()"], "answer": "COUNT()"},
        {"q": "Which feature removes duplicate values?", "options": ["Filter", "Conditional Formatting", "Remove Duplicates", "Data Validation"], "answer": "Remove Duplicates"},
        {"q": "Which function returns the current date?", "options": ["TIME()", "DATE()", "NOW()", "TODAY()"], "answer": "TODAY()"},
        {"q": "Which keyboard shortcut saves a workbook?", "options": ["Ctrl + S", "Ctrl + C", "Ctrl + V", "Ctrl + P"], "answer": "Ctrl + S"},
        {"q": "Which function joins text from multiple cells?", "options": ["TEXTJOIN()", "MERGE()", "JOIN()", "LINK()"], "answer": "TEXTJOIN()"},
        {"q": "Which Excel feature lets you summarize large datasets?", "options": ["Power Query", "Pivot Table", "Data Model", "Solver"], "answer": "Pivot Table"}
    ]
}


# === STREAMLIT PAGE SETUP ===
st.set_page_config(page_title="Professional Quiz & Certificate", layout="centered")
st.title("🎓 Interactive Professional Quiz Application")
st.caption("🧠 Topics: Python · Power BI · Excel")

# === USER DETAILS ===
name = st.text_input("Full Name")
email = st.text_input("Email (optional)")
dept = st.text_input("Department / Course")
topic = st.selectbox("Select a quiz topic:", list(QUIZ_TOPICS.keys()))

# === START QUIZ BUTTON ===
if topic:
    st.markdown("---")
    if st.button("🚀 Start Quiz"):
        st.session_state["start_quiz"] = True

# === QUIZ LOGIC ===
if st.session_state.get("start_quiz"):
    st.header(f"📘 {topic} Quiz")
    questions = QUIZ_TOPICS[topic]
    score = 0

    for i, q in enumerate(questions, start=1):
        st.subheader(f"Q{i}. {q['q']}")
        ans = st.radio("Choose your answer:", q["options"], key=f"q_{i}")
        if ans == q["answer"]:
            score += 1

    if st.button("Submit Quiz"):
        percent = (score / len(questions)) * 100
        st.success(f"✅ Your Score: {score}/{len(questions)} ({percent:.2f}%)")

        if percent >= 80:
            result = "Excellent - Certified!"
            st.balloons()
        elif percent >= 50:
            result = "Good Attempt - Certification Approved"
        else:
            result = "Needs Improvement - Reattempt Required"

        st.info(result)

        # === GENERATE CERTIFICATE PDF ===
        buffer = io.BytesIO()
        c = canvas.Canvas(buffer, pagesize=A4)
        width, height = A4

        # Background
        c.setFillColorRGB(0.9, 0.9, 0.98)
        c.rect(0, 0, width, height, fill=True, stroke=False)

        # Title
        c.setFillColorRGB(0, 0, 0.5)
        c.setFont("Helvetica-Bold", 26)
        c.drawCentredString(width / 2, height - 150, "Certificate of Achievement")

        # Body
        c.setFillColorRGB(0, 0, 0)
        c.setFont("Helvetica", 14)
        c.drawCentredString(width / 2, height - 200, f"This is to certify that")

        c.setFont("Helvetica-Bold", 20)
        c.drawCentredString(width / 2, height - 240, name if name else "Participant")

        c.setFont("Helvetica", 14)
        c.drawCentredString(width / 2, height - 280, f"from {dept if dept else 'N/A'}")
        c.drawCentredString(width / 2, height - 310, f"has successfully completed the {topic} Quiz")

        c.drawCentredString(width / 2, height - 340, f"Score: {score}/{len(questions)} ({percent:.2f}%)")
        c.drawCentredString(width / 2, height - 370, f"Result: {result}")

        date_str = datetime.date.today().strftime("%B %d, %Y")
        c.drawCentredString(width / 2, height - 420, f"Issued on {date_str}")

        # Signature line
        c.setFont("Helvetica-Oblique", 10)
        c.drawCentredString(width / 2, 80, "Authorized by: Professional Training Portal")
        c.line(width / 2 - 100, 100, width / 2 + 100, 100)

        c.save()
        buffer.seek(0)

        # === DOWNLOAD BUTTON ===
        st.download_button(
            label="📜 Download Your Certificate (PDF)",
            data=buffer,
            file_name=f"{name.replace(' ', '_')}_{topic}_Certificate.pdf",
            mime="application/pdf"
        )

