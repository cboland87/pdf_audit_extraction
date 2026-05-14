import os
import re
from pypdf import PdfReader, PdfWriter

# ===== CONFIG =====
INPUT_PDF = "reportSec250.ALL.072021.pdf"
OUTPUT_DIR = "GIAS_SEC250_By_Role"
ROLE_REGEX = re.compile(r"Security Role:\s+([A-Za-z0-9]+)")
# ==================

os.makedirs(OUTPUT_DIR, exist_ok=True)

reader = PdfReader(INPUT_PDF)

current_writer = None
current_role = None

def save_current(writer, role_name):
    if writer and role_name:
        output_path = os.path.join(
            OUTPUT_DIR, f"GIAS_{role_name}_2.pdf"
        )
        with open(output_path, "wb") as f:
            writer.write(f)

for page in reader.pages:
    text = page.extract_text() or ""
    match = ROLE_REGEX.search(text)

    if match:
        detected_role = match.group(1)

        # Only split when the role CHANGES
        if detected_role != current_role:
            save_current(current_writer, current_role)
            current_role = detected_role
            current_writer = PdfWriter()

    if current_writer:
        current_writer.add_page(page)

# Save final role
save_current(current_writer, current_role)
