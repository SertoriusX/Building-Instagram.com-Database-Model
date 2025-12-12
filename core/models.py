from core import db
from uuid import uuid4
from datetime import datetime
def generate_uuid():
    return uuid4().hex

class User(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    username = db.Column(db.String(80), unique=True, nullable=False)
    first_name = db.Column(db.String(120), unique=True, nullable=False)
    last_name = db.Column(db.String(120), unique=True, nullable=False)

    comment=db.relationship('Comment', backref='user', lazy=True)
    post=db.relationship('Post', backref='user', lazy=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __init__(self, username, first_name, last_name):
        self.username = username
        self.first_name = first_name
        self.last_name = last_name
def user_dict(user):
        return {
            'id': user.id,
            'username': user.username,
            'first_name': user.first_name,
            'last_name': user.last_name,
            'created_at': user.created_at.isoformat()
        }
class Follow(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    follower_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    followed_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __init__(self, follower_id, followed_id):
        self.follower_id = follower_id
        self.followed_id = followed_id
def follow_dict(follow):
        return {
            'id': follow.id,
            'follower_id': follow.follower_id,
            'followed_id': follow.followed_id,
            'created_at': follow.created_at.isoformat()
        }
class Post(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    title = db.Column(db.String(200), nullable=False)
    content = db.Column(db.Text, nullable=False)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    comment=db.relationship('Comment', backref='post', lazy=True)
    media=db.relationship('Media', backref='post', lazy=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __init__(self, title, content, user_id,):
        self.title = title
        self.content = content
        self.user_id = user_id
def post_dict(post):
    return {
        'id': post.id,
        'title': post.title,
        'content': post.content,
        'user_id': post.user_id,
        'username': post.user.username,  
        'created_at': post.created_at.isoformat()
    }

class Comment(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    content = db.Column(db.Text, nullable=False)
    post_id = db.Column(db.String(36), db.ForeignKey('post.id'), nullable=False)
    user_id = db.Column(db.String(36), db.ForeignKey('user.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __init__(self, content, post_id, user_id):
        self.content = content
        self.post_id = post_id
        self.user_id = user_id
def comment_dict(comment):
        return {
            'id': comment.id,
            'content': comment.content,
            'post_id': comment.post_id,
            'user_id': comment.user_id,
            'created_at': comment.created_at.isoformat()
        }

class Media(db.Model):
    id = db.Column(db.String(36), primary_key=True, default=generate_uuid)
    url = db.Column(db.String(200), nullable=False)
    post_id = db.Column(db.String(36), db.ForeignKey('post.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __init__(self, url, post_id):
        self.url = url
        self.post_id = post_id
def media_dict(media):
        return {
            'id': media.id,
            'url': media.url,
            'post_id': media.post_id,
            'created_at': media.created_at.isoformat()
        }
