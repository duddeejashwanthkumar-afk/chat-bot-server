import os
import uuid
import re

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def clean_text(text: str):
    """
    Remove markdown / html tags that break reportlab
    """

    # remove <br> tags
    text = text.replace("<br>", "\n")

    # remove any html tags
    text = re.sub(r"<.*?>", "", text)

    # remove markdown table pipes
    text = text.replace("|", " ")

    # remove markdown bold/italic
    text = text.replace("**", "")
    text = text.replace("*", "")

    return text


def generate_pdf(text):

    text = clean_text(text)

    os.makedirs("generated", exist_ok=True)

    filename = f"sop_{uuid.uuid4()}.pdf"
    filepath = os.path.join("generated", filename)

    styles = getSampleStyleSheet()
    story = []

    for line in text.split("\n"):
        if line.strip():
            story.append(Paragraph(line, styles["Normal"]))
            story.append(Spacer(1, 8))

    doc = SimpleDocTemplate(filepath)
    doc.build(story)

    return filepath, filename