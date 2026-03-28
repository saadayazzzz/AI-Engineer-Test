import os
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from reportlab.lib.utils import simpleSplit

def create_pdf(filename, title, content):
    c = canvas.Canvas(filename, pagesize=letter)
    width, height = letter
    
    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(72, height - 72, title)
    
    # Content
    c.setFont("Helvetica", 12)
    y_position = height - 100
    
    lines = simpleSplit(content, "Helvetica", 12, width - 144)
    for line in lines:
        if y_position < 72:
            c.showPage()
            c.setFont("Helvetica", 12)
            y_position = height - 72
        c.drawString(72, y_position, line)
        y_position -= 15
        
    c.save()

def generate_dummy_pdfs():
    os.makedirs("data", exist_ok=True)
    
    # PDF 1
    doc1_title = "Case Study: NexaTech Smart Home Launch"
    doc1_content = (
        "Client: NexaTech Electronics\n"
        "Campaign Objective: Launch the Vanguard Smart Security Hub.\n\n"
        "Strategy:\n"
        "We positioned Vanguard as a privacy-first alternative to major tech conglomerates. "
        "Our market research indicated affluent homeowners aged 35-55 highly value local AI processing. "
        "The campaign leveraged connected TV and LinkedIn to reach high-income tech enthusiasts.\n\n"
        "Results:\n"
        "The campaign yielded 24,000 pre-orders, surpassing our 20k target by 20%. "
        "Customer Acquisition Cost (CAC) was reduced by 14% compared to the Echo-Lite launch last year."
    )
    create_pdf("data/NexaTech_Case_Study.pdf", doc1_title, doc1_content)
    
    # PDF 2
    doc2_title = "Brand Guidelines: StrideGreen Footwear"
    doc2_content = (
        "Brand Purpose: StrideGreen exists to revolutionize the footwear industry with 100% sustainable materials.\n\n"
        "Tone of Voice:\n"
        "The brand voice must always be energetic, optimistic, and deeply environmentally conscious. "
        "We never use guilt-trip tactics regarding climate change; instead, we focus on empowering the runner. "
        "We refer to our followers not as 'customers', but as 'Green Pioneers'.\n\n"
        "Visual Identity:\n"
        "Primary colors are Forest Green (Hex #228B22) and Cloud White (Hex #F8F8FF). "
        "Always use natural, bright, and vibrant lighting in product photography. Never use gloomy or dark shadowy aesthetics."
    )
    create_pdf("data/StrideGreen_Brand_Guidelines.pdf", doc2_title, doc2_content)
    
    # PDF 3
    doc3_title = "Agency Capabilities & Pitch Deck 2026"
    doc3_content = (
        "About Us:\n"
        "We are Apex Marketing Agency, specialists in bridging physical products with digital dominance. "
        "Founded in 2018, our core philosophy is 'Data-Driven Creativity'.\n\n"
        "Services:\n"
        "- Social Media Marketing & Influencer Outreach\n"
        "- Programmatic Media Buying\n"
        "- SEO and Content Strategy\n"
        "- Experimental Web/AR Campaigns\n\n"
        "Case Study Highlight - Summit Surge:\n"
        "For Peak Performance Gear, our programmatic AR ads increased viewer engagement by 34%. "
        "Our media buy strictly targeted luxury outdoor publications."
    )
    create_pdf("data/Apex_Agency_Deck_2026.pdf", doc3_title, doc3_content)
    
    print("Successfully generated 3 dummy PDF documents in the 'data/' folder.")

if __name__ == "__main__":
    generate_dummy_pdfs()
