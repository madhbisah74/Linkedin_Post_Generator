import json
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_core.exeptions import OutputParserException


def process_posts(raw_file_path, processed_file_path="data/processed_posts.json"):
    enriched_posts = []
    with open(raw_file_path, encoding='utf-8') as file:
        posts = json.load(file)
        for post in posts:
             metadata = extract_metadata(post['text'])
             post_With_metadata = post | metadata
             enriched_posts.append(post_With_metadata)

    for epost in enriched_posts:
             print(epost)       

             post = { 'text': 'abc', 'engagement': 345}
             metadata = { 'line_count': 10,'language': 'English', 'tags': ['Mental Health', 'Motivation']
}
             
def extract_metadata(post):
     template = '''
     You are given a LinkedIn post. You need to extract number of lines, language of the post and tags.
     1. Return a valid JSON. No preamble.
     2. JSON object should have exactly three keys: line_count, language and tags.
     3. tags is an array of text tags. Extract maximum two tags.
     4. Language should be English or Hinglish (Hinglish means hindi + english)

     Here is the actual post on which you need to perform this task:
     {post}
     '''
     pt = PromptTemplate.from_template(template)
     
     return{
          'line_count': 10,
          'language': 'English',
          'tags': ['Mental Health', 'Motivation']
     }       

if __name__ == "__main__":
        process_posts("data/raw_posts.json", "data/processed_posts.json")
