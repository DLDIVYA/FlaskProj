from flask import Blueprint, request, jsonify
from sqlalchemy import or_, asc, func
from models import db, User

user_routes = Blueprint("user_routes", __name__)

@user_routes.route("/")
def home_route():
    return "Hello user, lets test API endpoints"

@user_routes.route("/api/users", methods=["GET"])
def get_users():
    page = request.args.get("page", 1, type=int)
    search = request.args.get("search", "", type=str)
    sort_field = request.args.get("sort", "firstname")

    query = User.query

    if search:
        search_pattern = f"%{search}%"
        query = query.filter(
            or_(
                User.firstname.ilike(search_pattern),
                User.lastname.ilike(search_pattern),
            )
        )

    if hasattr(User, sort_field):
        query = query.order_by(asc(getattr(User, sort_field)))

    users = query.paginate(page=page, per_page=5, error_out=False)

    return jsonify({
        "page": page,
        "total_pages": users.pages,
        "total_items": users.total,
        "data": [user.to_dict() for user in users.items]
    })

@user_routes.route("/api/users", methods=["POST"])
def create_user():
    data = request.json
    user = User(**data)
    db.session.add(user)
    db.session.commit()
    return jsonify(user.to_dict()), 201

@user_routes.route("/api/users/<int:id>", methods=["GET"])
def get_user(id):
    user = User.query.get_or_404(id)
    return jsonify(user.to_dict())

@user_routes.route("/api/users/<int:id>", methods=["PUT"])
def update_user(id):
    user = User.query.get_or_404(id)
    data = request.json

    for key, value in data.items():
        setattr(user, key, value)
    
    db.session.commit()
    return jsonify(user.to_dict())

@user_routes.route("/api/users/<int:id>", methods=["PATCH"])
def patch_user(id):
    user = User.query.get_or_404(id)
    data = request.json

    for key,value in data.items():
        if hasattr(user, key):
            setattr(user, key, value)

    db.session.commit()
    return jsonify(user.to_dict())

@user_routes.route("/api/users/<int:id>", methods=["DELETE"])
def delete_user(id):
    user = User.query.get_or_404(id)
    db.session.delete(user)
    db.session.commit()
    return jsonify({"message": "User deleted"})


@user_routes.route("/api/users/summary",methods=["GET"])
def summary():
    total_users = db.session.query(func.count(User.id)).scalar()
    avg_age = db.session.query(func.avg(User.age)).scalar()

    return jsonify({
        "total users": total_users,
        "average age": round(avg_age,2) if avg_age else None
    })
