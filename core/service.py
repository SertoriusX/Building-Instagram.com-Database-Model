from .models import User, Post,user_dict, post_dict
from . import db    

class UserService:
    @staticmethod
    def get_all_user():
        users=User.query.order_by(User.id.asc()).all()
        all_user=[user_dict(user) for user in users]
        return all_user
    @staticmethod
    def get_user_id(id):
        user = User.query.filter_by(id=id).first()
        return user
    @staticmethod
    def create_user(data):
        new_user=User(
            username=data['username'],
            first_name=data['first_name'],
            last_name=data['last_name'],
        )
        db.session.add(new_user)
        db.session.commit()
        return new_user
    @staticmethod
    def update_user(id,data):
        user = User.query.filter_by(id=id).first()
        if not user:
            return None
        user.username=data.get('username',user.username)
        user.first_name=data.get('first_name',user.first_name)
        user.last_name=data.get('last_name',user.last_name)
        db.session.commit()
        return user
    @staticmethod
    def delete_user(id):
        user = User.query.filter_by(id=id).first()
        if not user:
            return None
        db.session.delete(user)
        db.session.commit()
        return True






class PostService:
    @staticmethod
    def get_all_post():
        posts=Post.query.order_by(Post.id.asc()).all()
        all_post=[post_dict(post) for post in posts]
        return all_post
    @staticmethod
    def get_post_id(id):
        post = Post.query.filter_by(id=id).first()
        return post    
    @staticmethod
    def create_post(data):
        username = data.get('username')
        if not username:
            raise ValueError("username is required")

        user = User.query.filter_by(username=username).first()
        if not user:
            raise ValueError("User not found")

        new_post = Post(
            title=data['title'],
            content=data['content'],
            user_id=user.id
        )

        db.session.add(new_post)
        db.session.commit()
        return new_post

    @staticmethod
    def update_post(id,data):
        post = Post.query.filter_by(id=id).first()
        if not post:
            return None
        post.title=data.get('title',post.title)
        post.content=data.get('content',post.content)
        db.session.commit()
        return post
    
    @staticmethod
    def delete_post(id):
        post = Post.query.filter_by(id=id).first()
        if not post:
            return None
        db.session.delete(post)
        db.session.commit()
        return True