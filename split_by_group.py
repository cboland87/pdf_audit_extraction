import os
import re
from pypdf import PdfReader, PdfWriter

# ===== CONFIG =====
INPUT_PDF = "AFL250_04272026.pdf"
OUTPUT_DIR = "AFL250_By_Group"
GROUP_REGEX = re.compile(r"Group Profile:\s+([A-Za-z0-9]+)")
# ==================

os.makedirs(OUTPUT_DIR, exist_ok=True)

reader = PdfReader(INPUT_PDF)

current_writer = None
current_group = None

def save_current(writer, group_name):
    if writer and group_name:
        output_path = os.path.join(
            OUTPUT_DIR, f"AFL250_{group_name}.pdf"
        )
        with open(output_path, "wb") as f:
            writer.write(f)
        print(f"Created: {output_path}")

for page_number, page in enumerate(reader.pages, start=1):
    text = page.extract_text() or ""
    match = GROUP_REGEX.search(text)

    if match:
        detected_group = match.group(1)

        # Only start a new PDF if the group CHANGES
        if detected_group != current_group:
            save_current(current_writer, current_group)
            current_group = detected_group
            current_writer = PdfWriter()

    if current_writer:
        current_writer.add_page(page)

# Save final group
save_current(current_writer, current_group)

print("✅ AFL250 split complete (fixed).")
