from marshmallow import Schema, fields

class UserSchema(Schema):
    id = fields.Integer(required=True, dump_only=True)
    first_name = fields.String(required=True)
    last_name = fields.String(required=True)
    email =  fields.Email(required=True)
    age = fields.Integer()
    password = fields.String(required=True, load_only=True)

class JournalSchema(Schema):
    title = fields.String(required=True)
    description = fields.String()