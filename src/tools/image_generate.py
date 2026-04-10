from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

def generate_image(prompt:str)->str:
    """
    使用DALL-E 2根据给定的prompt生成一张图片,并返回图片的URL
    prompt(str):用于生成图片的描述性文本
    """
    client = OpenAI()

    try:
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality="standard",
            n=1
        )
        image_url = response.data[0].url
        print(response.data)
        print(f"Image generated successfully! URL:{image_url}")
        return image_url
    except Exception as e:
        print(f"---Failed to generate image:{e}")
        return f"Error! Could not generate image. Details:{e}"

if __name__ == '__main__':
    test_prompt = "一只可爱的猫咪正在阳光下的书桌上喝着一杯燕麦拿铁，风格是温暖的卡通插画。"
    url = generate_image(test_prompt)
    print(f"Generated Image URL: {url}")
