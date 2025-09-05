# import requests
# import json
#
# from apps.mood.dto import SentimentDTO
#
# response = requests.post(
#     url="https://openrouter.ai/api/v1/chat/completions",
#     headers={
#         "Authorization": "Bearer <OPENROUTER_API_KEY>",
#         "Content-Type": "application/json",
#         "HTTP-Referer": "<YOUR_SITE_URL>",  # Optional. Site URL for rankings on openrouter.ai.
#         "X-Title": "<YOUR_SITE_NAME>",  # Optional. Site title for rankings on openrouter.ai.
#
#     },
#     data=json.dumps({
#         "model": "deepseek/deepseek-chat-v3.1:free",
#         "messages": [
#             {
#                 "role": "user",
#                 "content": "Проанализируй настроение данного текста и определи его одним из трёх слов:"
#                            " позитивное, нейтральное или негативное. "
#                            "Также дай короткую рекомендацию или комплимент, в зависимости от настроения."
#             },
#             {
#                 "role": "user",
#                 "content": SentimentInDto.text
#             }
#         ],
#
#     })
# )