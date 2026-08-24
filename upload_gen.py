import os

GITHUB_USERNAME = "Testermt"
REPO_NAME = "myvideo"
BRANCH = "main"

print("--- Auto Link Generator ---")
base_title = input("Enter base title for this batch (e.g., GTA 6 Car Drive Clip): ").strip()
if not base_title:
    base_title = "GTA 6 Gameplay"

print("\nGenerating links...\n")

clip_number = 1
for filename in sorted(os.listdir(".")):
    if filename.endswith(".mp4"):
        raw_link = f"https://raw.githubusercontent.com/{GITHUB_USERNAME}/{REPO_NAME}/{BRANCH}/{filename}"
        
        # Automatic numbering with base title
        print(f'{{ title: "{base_title} #{clip_number}", views: "45K views", time: "1 hour ago", src: "{raw_link}", duration: "0:11" }},')
        clip_number += 1
