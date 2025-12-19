import os
from dotenv import load_dotenv
import google.generativeai as genai

def verify():
    print("Checking environment...")
    load_dotenv()
    
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("GEMINI_API_KEY value is missing in .env")
        return

    print(f"Found API Key: {api_key[:5]}...{api_key[-4:]}")

    try:
        genai.configure(api_key=api_key)
        print("Listing available models...")
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(f"   - {m.name}")
        
        print("\nListing available embedding models...")
        for m in genai.list_models():
            if 'embedContent' in m.supported_generation_methods:
                print(f"   - {m.name}")
        
        # model = genai.GenerativeModel('gemini-1.5-flash')
        # response = model.generate_content("Hello, can you hear me?")
        # print(f"API Response Received: {response.text.strip()}")
        # print("API Key is WORKING!")
    except Exception as e:
        print(f"API Call Failed: {str(e)}")

if __name__ == "__main__":
    verify()
