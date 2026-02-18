import json
import pandas as pd

class FewShotPosts:
    def __init__(self, file_path="data/processed_posts.json"):
        # self.file_path = file_path
        # self.posts = self.load_posts()
        self.df = None
        self.unified_tags = None
        self.load_posts(file_path)

    def load_posts(self, file_path):
        with open(file_path, encoding="utf-8") as file:
            posts = json.load(file)
            self.df = pd.json_normalize(posts)
            self.df["Length"] = self.df["line_count"].apply(self.categorize_length)
            all_tags = self.df["tags"].apply(lambda x: x).sum() 
            self.unified_tags = set(list(all_tags))

    def categorize_length(self, line_count):
        if line_count <= 20:
            return "Short"
        elif 20 < line_count <= 30:
            return "Medium"
        else:
            return "Long"
        
    def get_tags(self):
        return self.unified_tags
    
    def get_filtered_posts(self, length, language, tag):
        filtered_df = self.df[
            (self.df["Length"] == length) &
            (self.df["language"] == language) &
            (self.df["tags"].apply(lambda tags: tag in tags))
        ]
        return filtered_df.to_dict(orient="records")
        
if __name__ == "__main__":
    fsp = FewShotPosts()
    posts = fsp.get_filtered_posts("Short", "Hinglish", "ChatGPT")
    print(posts)