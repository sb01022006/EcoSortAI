from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import getSampleStyleSheet

import os


def generate_report(
        waste_type,
        confidence,
        carbon,
        water,
        energy):

    if not os.path.exists("reports"):
        os.makedirs("reports")

    filename = f"reports/{waste_type}_report.pdf"

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph(
            "EcoSort AI Sustainability Report",
            styles['Title']
        )
    )

    story.append(Spacer(1,20))

    story.append(
        Paragraph(
            f"Waste Type: {waste_type}",
            styles['Normal']
        )
    )

    story.append(
        Paragraph(
            f"Confidence: {confidence*100:.2f}%",
            styles['Normal']
        )
    )

    story.append(
        Paragraph(
            f"CO₂ Saved: {carbon} kg",
            styles['Normal']
        )
    )

    story.append(
        Paragraph(
            f"Water Saved: {water} L",
            styles['Normal']
        )
    )

    story.append(
        Paragraph(
            f"Energy Saved: {energy} kWh",
            styles['Normal']
        )
    )

    story.append(
        Paragraph(
            "Supports SDG 11, SDG 12 and SDG 13",
            styles['Normal']
        )
    )

    doc.build(story)

    return filename