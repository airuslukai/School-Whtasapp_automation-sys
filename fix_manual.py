import codecs

# Read the file
with codecs.open(r'C:\Users\KUSHAGRA TIWARI\OneDrive\Desktop\Whtsapp-Automation For Schools and collages\KV_Etawah_User_Manual.html', 'r', 'utf-8') as f:
    content = f.read()

# Fix the deployment link
content = content.replace(
    'href="#deployment" class="nav-link">Deployment<',
    'href="#api-setup" class="nav-link">API & Deployment<'
)

# Write back
with codecs.open(r'C:\Users\KUSHAGRA TIWARI\OneDrive\Desktop\Whtsapp-Automation For Schools and collages\KV_Etawah_User_Manual.html', 'w', 'utf-8') as f:
    f.write(content)

print("✅ Fixed deployment link in user manual!")
print("✅ The 'Deployment' button now points to 'API & Deployment' section")
