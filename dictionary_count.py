CREATIVE_ASSETS = [
    {
        'asset_id': 'img-001',
        'type': 'image',
        'data': {
            'url': 'https://example.com/image1.jpg',
            'alt_text': 'A beautiful mountain landscape.'
        }
    },
    {
        'asset_id': 'txt-002',
        'type': 'text',
        'data': {
            'headline': 'Sign Up Today and Save!',
            'description': 'Join our newsletter for 20% off your first order.'
        }
    },
    {
        'asset_id': 'img-003',
        'type': 'image',
        'data': {
            'url': 'https://example.com/image2.png',
            'alt_text': 'A modern company logo.'
        }
    },
    {
        'asset_id': 'txt-004',
        'type': 'text',
        'data': {
            'headline': 'Limited Time Offer',
            'description': 'Don\'t miss out on our seasonal specials.'
        }
    }
]

count_img = 0
count_txt = 0

for i in CREATIVE_ASSETS:
    print("ID: " + i['asset_id'], "Type: " + i['type'])
    if i['type'] == 'text':
        print("Headline: " + i['data']['headline'])

for i in CREATIVE_ASSETS:
    if i['type'] == 'image':
        count_img += 1
    elif i['type'] == 'text':
        count_txt += 1

print(f"Image Assets: {count_img}")
print(f"Text Assets: {count_txt}")