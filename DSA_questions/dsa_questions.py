import requests
from bs4 import BeautifulSoup
import pandas as pd

# URL of the GFG page
url = "https://www.geeksforgeeks.org/blogs/must-coding-questions-company-wise/"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
}

# Fetch page
response = requests.get(url, headers=headers)
soup = BeautifulSoup(response.text, "html.parser")

data = []

# Find all company sections (usually H2 headings)
companies = soup.find_all("h2")

for company in companies:
    company_name = company.text.strip()
    next_node = company.find_next_sibling()
    current_level = None

    while next_node and next_node.name != "h2":
        text = next_node.text.strip()

        # Detect difficulty headings
        if "Easy" in text and not next_node.find("li"):
            current_level = "Easy"
        elif "Medium" in text and not next_node.find("li"):
            current_level = "Medium"
        elif "Hard" in text and not next_node.find("li"):
            current_level = "Hard"

        # Extract questions from unordered lists
        if next_node.name == "ul":
            for li in next_node.find_all("li"):
                a_tag = li.find("a")

                if a_tag:
                    question_text = a_tag.text.strip()
                    question_link = a_tag.get("href")

                    # Convert relative URLs to absolute
                    if question_link and question_link.startswith("/"):
                        question_link = "https://www.geeksforgeeks.org" + question_link

                else:
                    question_text = li.text.strip()
                    question_link = ""

                data.append({
                    "Company": company_name,
                    "Difficulty": current_level if current_level else "",
                    "Question": question_text,
                    "Link": question_link
                })

        next_node = next_node.find_next_sibling()

# Convert to DataFrame
df = pd.DataFrame(data)

# Save to Excel
output_file = "gfg_company_questions_with_links.xlsx"
df.to_excel(output_file, index=False)

print(f"Saved {len(df)} questions to {output_file}")