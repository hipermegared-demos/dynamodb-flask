from flask import Flask, jsonify, request
from decouple import config
import boto3
import uuid

AWS_ACCESS_KEY_ID     = config("AWS_ACCESS_KEY")
AWS_SECRET_ACCESS_KEY = config("AWS_SECRET_ACCESS_KEY")
REGION_NAME           = config("AWS_REGION")

client = boto3.client(
    'dynamodb',
    aws_access_key_id     = AWS_ACCESS_KEY_ID,
    aws_secret_access_key = AWS_SECRET_ACCESS_KEY,
    region_name           = REGION_NAME,
)
resource = boto3.resource(
    'dynamodb',
    aws_access_key_id     = AWS_ACCESS_KEY_ID,
    aws_secret_access_key = AWS_SECRET_ACCESS_KEY,
    region_name           = REGION_NAME,
)
productos = resource.Table("productos")

app = Flask(__name__)

@app.route('/', methods = ['GET'])
def all():
    res = productos.scan()
    return jsonify(res["Items"])

@app.route('/byId/<id>', methods=["GET"])
def byId(id):
    res = productos.get_item(Key={'id': id})
    return jsonify(res["Item"])

@app.route('/', methods=["POST"])
def create():
    data = request.json
    productos.put_item(Item={'id': str(uuid.uuid1()),'nombre': data["nombre"], 'costo': data["costo"]})
    return {}, 200

@app.route("/<id>", methods=["DELETE"])
def delete(id):
    productos.delete_item(Key={'id': id})
    return {}, 200

app.run(debug=True)