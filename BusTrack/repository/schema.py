# contains marshmallow schema models,which should be return as json output on api call
from BusTrack import ma
from marshmallow import fields as f


class UserSchema(ma.Schema):
    first_name = f.Str()
    last_name = f.Str()
    phone = f.Str()
    address = f.Str()


class UserLoginSchema(ma.Schema):
    email = f.Str()
    phone = f.Str()
    api_token = f.Str()
    user_id = f.Int()


class BasicBusSchema(ma.Schema):
    id = f.Int()
    name = f.Str()
    vehicle_number = f.Str()


class KidProfileSchema(ma.Schema):
    id = f.Int()
    name = f.Str()
    section = f.Str()
    photo = f.Str()
    parent = f.Nested(UserSchema)
    bus = f.Nested(BasicBusSchema)


class KidsProfileSchema(ma.Schema):
    id = f.Int()
    name = f.Str()
    section = f.Str()
    photo = f.Str()


# prop to export
user_schema = UserSchema()
users_schema = UserSchema(many=True)

user_login_schema = UserLoginSchema()

kid_profile_schema = KidProfileSchema()

kids_profile_schema = KidsProfileSchema(many=True)
