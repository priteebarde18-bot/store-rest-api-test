import os

from flask import Flask
from flask_restful import Api
from flask_jwt_extended import JWTManager,jwt_required

from Rest_API_II.starter_code.security import  authenticate,login

from Rest_API_II.starter_code.resources.item import Item, ItemList
from Rest_API_II.starter_code.resources.store import Store, StoreList
from Rest_API_II.starter_code.resources.users import UserRegister
from Rest_API_II.starter_code.db import db
app = Flask(__name__)
app.secret_key = 'lolbro19'
api = Api(app)
jwt = JWTManager(app)
@app.route('/auth', methods=['POST'])  #/auth
def login_user():
    return login()

app.config['DEBUG'] = True

app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///data.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False




api.add_resource(Store, '/store/<string:name>')
api.add_resource(Item, '/item/<string:name>')
api.add_resource(ItemList, '/items')
api.add_resource(StoreList, '/stores')
api.add_resource(UserRegister, '/register')
db.init_app(app)


if __name__ == '__main__':



    if app.config['DEBUG']:

       with app.app_context():
           def create_tables():
               db.create_all()

    app.run(port=5000)
