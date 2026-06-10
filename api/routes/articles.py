from flask import Blueprint, jsonify, request, current_app

articles_bp = Blueprint("articles", __name__, url_prefix="/api/articles")


@articles_bp.route("", methods=["GET"])
def list_articles():
    page = request.args.get("page", 1, type=int)
    per_page = request.args.get("per_page", 20, type=int)

    db = current_app.extensions.get("db")
    if db is None:
        return jsonify({"articles": [], "total": 0, "page": page, "per_page": per_page})

    from pipeline.storage import ArticleRow
    from sqlalchemy import func

    total = db.query(func.count(ArticleRow.id)).filter(ArticleRow.is_deleted == False).scalar() or 0
    offset = (page - 1) * per_page
    rows = (
        db.query(ArticleRow)
        .filter(ArticleRow.is_deleted == False)
        .order_by(ArticleRow.id.desc())
        .offset(offset)
        .limit(per_page)
        .all()
    )

    articles = [
        {
            "id": r.id,
            "title": r.title,
            "url": r.url,
            "source": r.source,
            "author": r.author,
            "status": r.status,
            "crawled_at": r.crawled_at,
        }
        for r in rows
    ]
    return jsonify({"articles": articles, "total": total, "page": page, "per_page": per_page})
