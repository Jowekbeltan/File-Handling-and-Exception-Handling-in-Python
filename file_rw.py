# file_rw.py

# Open input file and read contents
with open("input.txt", "r") as infile:
    content = infile.read()

# Modify the content (example: convert to uppercase)
modified_content = content.upper()

# Write modified content to a new file
with open("output.txt", "w") as outfile:
    outfile.write("Modified File Content:\n")
    outfile.write(modified_content)

print("✅ File successfully read and modified content written to output.txt")
