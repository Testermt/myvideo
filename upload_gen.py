import os

GITHUB_USERNAME = "Testermt"
REPO_NAME = "myvideo"
BRANCH = "main"

print("Generating GitHub raw links for your videos...\n")

clip_number = 1
for filename in os.listdir("."):
    if filename.endswith(".mp4"):
        raw_link = f"https://raw.githubusercontent.com/{GITHUB_USERNAME}/{REPO_NAME}/{BRANCH}/{filename}"
        print(f'{{ title: "GTA 6 Clip #{clip_number}", views: "45K views", time: "1 hour ago", src: "{raw_link}", duration: "0:11" }},')
        clip_number += 1
