from django.db import models

class BloggerData:
    def __init__(self):
        self.bloggers = {
            1: {
                'name': 'Іван Блогер',
                'category': 'Технології',
                'description': 'Огляди гаджетів і tech-новини.',
                'social': 'https://instagram.com/ivanbloger'
            },
            2: {
                'name': 'Марія Лайфстайл',
                'category': 'Лайфстайл',
                'description': 'Про щастя, баланс і каву.',
                'social': 'https://tiktok.com/@maria_life'
            }
        }

    def get_all(self):
        return self.bloggers

    def get_by_id(self, blogger_id):
        return self.bloggers.get(blogger_id)