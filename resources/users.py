from flask_restful import Resource, reqparse
from Rest_API_II.starter_code.models.user import UserModel

class UserRegister(Resource):
    """
    This resource allows users to register by sending
    POST request with username and password
    """
    parser = reqparse.RequestParser()
    parser.add_argument('username',
                        type=str,
                        required=True,
                        help="This field cannot be blank",
                        location=['form','json']
                        )
    parser.add_argument('password',
                        type=str,
                        required=True,
                        help="This field cannot be blank",
                        location=['form','json']
                        )
    def post(self):
        data = self.parser.parse_args()
        if UserModel.find_by_username(data['username']):
            return {'message': 'A user with {} name already exists.'.format(data['username'])}, 400
        user = UserModel(**data)
        user.save_to_db()

        return {'message' : 'User {} registered successfully.'.format(data['username'])}, 201


