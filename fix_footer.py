import os

files = ['index.html', 'courses.html', 'course.html', 'about.html', 'contact.html', 'testimonial.html']

script_html = """    </div>
    <script>
        function toggleSidebar() {
            document.getElementById('dashSidebar').classList.toggle('open');
            document.getElementById('sidebarOverlay').classList.toggle('show');
        }
    </script>
</body>"""

for filename in files:
    if not os.path.exists(filename):
        continue
    with open(filename, 'r') as f:
        content = f.read()

    # Check if the function definition is missing
    if 'function toggleSidebar()' not in content:
        # We also need to close the .main-wrapper before the script
        content = content.replace('</body>', script_html)

        with open(filename, 'w') as f:
            f.write(content)
        print(f"Fixed {filename}")
