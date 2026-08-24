import os

GITHUB_USERNAME = "Testermt"
REPO_NAME = "myvideo"
BRANCH = "main"

print("--- Subfolder Link Generator ---")
# Subfolder ka naam input lo (jaise Gta6fight ya Gta6car)
subfolder = input("Enter subfolder name (e.g., Gta6fight): ").strip()
base_title = input("Enter base title for this batch (e.g., GTA 6 Fighting Clip): ").strip()

if not base_title:
    base_title = "GTA 6 Gameplay"

print("\nGenerating links...\n")

clip_number = 1

# Agar subfolder diya hai toh uske andar ki files dekho, nahi toh current folder ki
search_path = subfolder if subfolder else "."

for filename in sorted(os.listdir(search_path)):
    if filename.endswith(".mp4"):
        # Link mein subfolder ka path automatically include ho jayega
        if subfolder:
            raw_link = f"https://raw.githubusercontent.com/{GITHUB_USERNAME}/{REPO_NAME}/{BRANCH}/{subfolder}/{filename}"
        else:
            raw_link = f"https://raw.githubusercontent.com/{GITHUB_USERNAME}/{REPO_NAME}/{BRANCH}/{filename}"
        
        print(f'{{ title: "{base_title} #{clip_number}", views: "45K views", time: "1 hour ago", src: "{raw_link}", duration: "0:11" }},')
        clip_number += 1
