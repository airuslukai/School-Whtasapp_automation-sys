import codecs

# Read the file
with codecs.open(r'C:\Users\KUSHAGRA TIWARI\OneDrive\Desktop\Whtsapp-Automation For Schools and collages\KV_Etawah_User_Manual.html', 'r', 'utf-8') as f:
    content = f.read()

# Update the developer section to include class and school info
old_text = '<p style="font-size: 1.1rem; margin: 1rem 0;">Full-Stack Developer & AI Enthusiast</p>'
new_text = '''<p style="font-size: 1.1rem; margin: 1rem 0;">Full-Stack Developer & AI Enthusiast</p>
        <p style="font-size: 1rem; margin: 0.5rem 0; opacity: 0.9;">
          <strong>Class 11th Commerce Student</strong><br>
          Kendriya Vidyalaya Etawah
        </p>'''

content = content.replace(old_text, new_text)

# Write back
with codecs.open(r'C:\Users\KUSHAGRA TIWARI\OneDrive\Desktop\Whtsapp-Automation For Schools and collages\KV_Etawah_User_Manual.html', 'w', 'utf-8') as f:
    f.write(content)

print("✅ Updated developer section with:")
print("   - Class: 11th Commerce")
print("   - School: Kendriya Vidyalaya Etawah")
