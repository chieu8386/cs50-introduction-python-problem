import emoji

prompt = (input("Input: "))
convert_emoji = emoji.emojize(prompt, language = 'alias')

print (f"Output: {convert_emoji}")
    
