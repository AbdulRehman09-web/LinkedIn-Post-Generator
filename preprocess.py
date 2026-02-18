import json
from urllib import response
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exceptions import OutputParserException
from llm_helper import llm

def process_post(raw_file_path,processed_file_path="data/processed_posts.json"):
    with open(raw_file_path, encoding="utf-8") as file:
        posts = json.load(file)
        print(posts)
        enriched_posts = []
        for post in posts:
            metadata = extract_metadata(post['text'])
            post_with_metadata = post | metadata
            enriched_posts.append(post_with_metadata)
    unified_tags = get_unified_tags(enriched_posts)
    for post in enriched_posts:
        current_tags = post['tags']
        new_tags = {unified_tags.get(tag, tag) for tag in current_tags}
        post['tags'] = list(new_tags)

    with open(processed_file_path, 'w', encoding="utf-8") as file:
        json.dump(enriched_posts, file, ensure_ascii=False, indent=4)

def extract_metadata(post):
    template ='''
    You are given a LinkedIn post. You need to extract number of lines, language of the post and tags.
    1. Return a valid JSON. No preamble.
    2. JSON object should have exactly three keys: line_count, language and tags.
    3. tags is an array of text tags. Extract maximum five tags.
    4. Language should be English or Hinglish (Hinglish means hindi + english)

    Here is the actual post on which you need to perform this task:
    {post}
    '''

    pt = PromptTemplate.from_template(template)
    chain = pt | llm
    response = chain.invoke(input={"post": post})
    res = {}
    try:
        json_parser = JsonOutputParser()
        res = json_parser.parse(response.content)
    except OutputParserException as e:
        print("Failed to parse JSON:", e)

    return res

def get_unified_tags(post_with_metadata):
    all_tags = set()
    for post in post_with_metadata:
        all_tags.update(post['tags'])
    unique_tags_list = ', '.join(all_tags)

    template = '''You are given a list of tags extracted from LinkedIn posts related to Artificial Intelligence, Machine Learning, and Data Science.
    Your task is to unify and merge tags following these rules:

    1. Tags that are similar or synonymous should be merged into a single, concise tag.
    Example 1: "AI", "Artificial Intelligence", "Artificial Intelligence Technology" → "Artificial Intelligence"
    Example 2: "Machine Learning", "ML", "ML Models" → "Machine Learning"
    Example 3: "Large Language Models", "LLM", "LLMs" → "Large Language Models"
    Example 4: "Generative AI", "GenAI", "AI Content Generation" → "Generative AI"
    Example 5: "AI Agents", "Agentic AI", "Autonomous Agents" → "AI Agents"
    Example 6: "Data Science", "Data Analytics", "Data Analysis" → "Data Science"
    Example 7: "Automation", "AI Automation", "Intelligent Automation" → "Automation"
    Example 8: "Deep Learning", "Neural Networks" → "Deep Learning"

    2. Each unified tag must follow **Title Case**.
    Example: "Artificial Intelligence", "Machine Learning", "Data Science"

    3. Output a **JSON object only**, with **no preamble**.

    4. The JSON should map **original tag → unified tag**.
    Example: {{"AI": "Artificial Intelligence", "ML": "Machine Learning"}}

    Here is the list of tags to unify:
    {tags}
    '''

    pt = PromptTemplate.from_template(template)
    chain = pt | llm
    response = chain.invoke(input={"tags": str(unique_tags_list)})
    res = {}
    try:
        json_parser = JsonOutputParser()
        res = json_parser.parse(response.content)
    except OutputParserException:
        print("Failed to parse JSON:", response.content)

    return res

if __name__ == "__main__":
    process_post("data/raw_posts.json","data/processed_posts.json")