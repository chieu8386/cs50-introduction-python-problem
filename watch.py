import re

def main():
    print (parse(input("HTML: ")))

def parse(s):
    matches = re.search (r'<iframe src="https?://(?:www\.)?youtube\.com/embed/([\w-]+)"\></iframe>', s)

    if matches:
        video_id = matches.group(1)
        return f"https://youtu.be/{video_id}"
    else:
        return None

if __name__ == "__main__":
    main()