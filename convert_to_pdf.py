import markdown2
import os

# Read the markdown file
input_file = r"C:\Users\KUSHAGRA TIWARI\.gemini\antigravity\brain\2d4141cc-ab0f-4178-9e63-5d0c64ffc2eb\user_manual.md"
output_file = r"C:\Users\KUSHAGRA TIWARI\OneDrive\Desktop\Whtsapp-Automation For Schools and collages\KV_Etawah_User_Manual.html"

with open(input_file, 'r', encoding='utf-8') as f:
    markdown_content = f.read()

# Convert to HTML
html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <meta charset="UTF-8">
    <title>KV Etawah User Manual</title>
    <style>
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            line-height: 1.6;
            max-width: 900px;
            margin: 0 auto;
            padding: 40px;
            color: #333;
        }}
        h1 {{
            color: #2563eb;
            border-bottom: 3px solid #2563eb;
            padding-bottom: 10px;
        }}
        h2 {{
            color: #1e40af;
            margin-top: 30px;
            border-bottom: 2px solid #e5e7eb;
            padding-bottom: 8px;
        }}
        h3 {{
            color: #3b82f6;
            margin-top: 20px;
        }}
        code {{
            background: #f1f5f9;
            padding: 2px 6px;
            border-radius: 3px;
            font-family: 'Courier New', monospace;
        }}
        pre {{
            background: #1e293b;
            color: #e2e8f0;
            padding: 15px;
            border-radius: 5px;
            overflow-x: auto;
        }}
        pre code {{
            background: none;
            color: inherit;
        }}
        table {{
            border-collapse: collapse;
            width: 100%;
            margin: 20px 0;
        }}
        th, td {{
            border: 1px solid #e5e7eb;
            padding: 12px;
            text-align: left;
        }}
        th {{
            background: #f8fafc;
            font-weight: 600;
        }}
        blockquote {{
            border-left: 4px solid #3b82f6;
            padding-left: 20px;
            margin: 20px 0;
            color: #64748b;
        }}
        .page-break {{
            page-break-after: always;
        }}
    </style>
</head>
<body>
{markdown2.markdown(markdown_content, extras=['tables', 'fenced-code-blocks', 'code-friendly'])}
</body>
</html>
"""

# Write HTML file
with open(output_file, 'w', encoding='utf-8') as f:
    f.write(html_content)

print(f"✅ HTML file created: {output_file}")
print("\nTo convert to PDF:")
print("1. Open the HTML file in your browser")
print("2. Press Ctrl+P (Print)")
print("3. Select 'Save as PDF'")
print("4. Click 'Save'")
