from src.extract_text import extract_text_from_pdf
from src.extract_images import extract_images
from src.process_data import extract_structured_data, merge_data
from src.generate_ddr import generate_ddr
import os


# Load prompts
def load_prompt(path):
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main():
    # File paths
    inspection_pdf = "data/Sample_Report.pdf"
    thermal_pdf = "data/Thermal_Images.pdf"

    # ✅ DEBUG: Check files
    print("\n🔍 Checking input files...\n")

    if not os.path.exists(inspection_pdf):
        print(f"❌ Missing file: {inspection_pdf}")
        return
    if not os.path.exists(thermal_pdf):
        print(f"❌ Missing file: {thermal_pdf}")
        return

    print(f"✅ Inspection file found | Size: {os.path.getsize(inspection_pdf)} bytes")
    print(f"✅ Thermal file found   | Size: {os.path.getsize(thermal_pdf)} bytes")

    if os.path.getsize(inspection_pdf) == 0:
        print("❌ Inspection PDF is empty. Please re-add the file.")
        return

    if os.path.getsize(thermal_pdf) == 0:
        print("❌ Thermal PDF is empty. Please re-add the file.")
        return

    print("\n📄 Extracting text...\n")

    # Extract text
    inspection_text = extract_text_from_pdf(inspection_pdf)
    thermal_text = extract_text_from_pdf(thermal_pdf)

    print("✅ Text extraction completed")

    print("\n🖼️ Extracting images...\n")

    # Extract images
    extract_images(inspection_pdf, "output/images/inspection")
    extract_images(thermal_pdf, "output/images/thermal")

    print("✅ Image extraction completed")

    print("\n🧠 Loading prompts...\n")

    # Load prompts
    extraction_prompt = load_prompt("prompts/extraction_prompt.txt")
    merge_prompt = load_prompt("prompts/merge_prompt.txt")
    ddr_prompt = load_prompt("prompts/ddr_prompt.txt")

    print("✅ Prompts loaded")

    print("\n🤖 Processing with AI...\n")

    # Process
    inspection_data = extract_structured_data(inspection_text, extraction_prompt)
    thermal_data = extract_structured_data(thermal_text, extraction_prompt)

    merged_data = merge_data(inspection_data, thermal_data, merge_prompt)

    final_ddr = generate_ddr(merged_data, ddr_prompt)

    print("✅ AI processing completed")

    print("\n💾 Saving output...\n")

    # Ensure output folder exists
    os.makedirs("output", exist_ok=True)

    # Save output
    with open("output/final_ddr.md", "w", encoding="utf-8") as f:
        f.write(final_ddr)

    print("✅ DDR Generated Successfully!")
    print("📄 Output saved at: output/final_ddr.md\n")


if __name__ == "__main__":
    main()