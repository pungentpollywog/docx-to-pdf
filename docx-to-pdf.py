import sys
import subprocess
import os



def convert_to_pdf_libre_office(docx_path, output_dir):
    libreoffice_exec = r'C:\Program Files\LibreOffice\program\soffice.exe'
    # Command to run LibreOffice in headless mode for conversion
    # 'pdf:writer_pdf_Export' is the filter for saving as PDF
    command = [
        libreoffice_exec, # "soffice.exe", # "libreoffice",
        "--headless",
        "--convert-to",
        "pdf:writer_pdf_Export",
        "--outdir",
        output_dir,
        docx_path
    ]

    try:
        subprocess.run(command, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
        print(f"Successfully converted {os.path.basename(docx_path)}")
    except subprocess.CalledProcessError as e:
        print(f"Error converting {os.path.basename(docx_path)}: {e.stderr.decode()}")
    except FileNotFoundError:
        print("Error: LibreOffice executable not found. Make sure it's installed and in your PATH.")



if __name__ == "__main__":
    # Check if the correct number of arguments is provided
    if len(sys.argv) < 3:
        print("Usage: python script.py <docx-path> <pdf-out-path>")
        sys.exit(1)
    
    # Access arguments
    source_path = sys.argv[1]
    dest_path = sys.argv[2]
    
    print(f"Argument 1: {source_path}")
    print(f"Argument 2: {dest_path}")

convert_to_pdf_libre_office(source_path, dest_path)
