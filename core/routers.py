from flask import jsonify, request
from . import app
from .service import UserService,PostService
from .models import user_dict,post_dict


@app.route('/user',methods=['GET'])
def get_user():
    service=UserService()
    user=service.get_all_user()
    return jsonify(user),200

@app.route('/user/<string:id>',methods=['GET'])
def get_user_by_id(id):
    service=UserService()
    user=service.get_user_id(id)
    if user:
        return jsonify(user)
    else:
        return jsonify({'message': 'User member not found'}), 404
    
@app.route('/user',methods=['POST'])
def create_user():
    data =request.get_json()
    service = UserService()
    new_user=service.create_user(data)
    return jsonify({"user":user_dict(new_user)})

@app.route('/user/<string:id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()
    service = UserService()
    updated_user = service.update_user(id, data)
    if updated_user:
        return jsonify({'message': 'User updated successfully'}), 200
    else:
        return jsonify({'message': 'User not found'}), 404
    

@app.route('/user/<string:id>', methods=['DELETE'])
def delete_user(id):
    service =UserService()
    user=service.delete_user(id)
    if user:
        return jsonify({'message': 'User deleted successfully'}), 200
    else:
        return jsonify({'message': 'User not found'}), 404


@app.route('/post',methods=['GET'])
def get_all_posts():
    service =PostService()
    post=service.get_all_post()
    return post

@app.route('/post/<string:id>',methods=['GET'])
def get_all_post_by_id(id):
    service=PostService()
    post =service.get_post_id(id)
    if post:
        return jsonify(post)
    else:
        return jsonify({'message': 'Post not found'}), 404

@app.route('/post', methods=['POST'])
def create_post():
    data = request.get_json()
    print("DEBUG POST DATA:", data) 
    service = PostService()
    try:
        post = service.create_post(data)
        return jsonify({"post": post_dict(post)}), 201
    except ValueError as e:
        print("ERROR:", e) 
        return jsonify({"error": str(e)}), 400

@app.route('/post/<string:id>',methods=['PUT'])
def update_post(id):
    data=request.get_json()
    service=PostService()
    updated_post=service.update_post(id,data)
    if updated_post:
        return jsonify({'message': 'Post updated successfully'}), 200
    else:
        return jsonify({'message': 'Post not found'}), 404
    
@app.route('/post/<string:id>',methods=['DELETE'])
def delete_post(id):
    service=PostService()
    delete_post=service.delete_post(id)
    if delete_post:
        return jsonify({'message': 'Post delete successfully'}), 200
    else:
        return jsonify({'message': 'Post not found'}), 404