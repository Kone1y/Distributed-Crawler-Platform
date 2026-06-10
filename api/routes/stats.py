from flask import Blueprint, jsonify, request, current_app

stats_bp = Blueprint("stats", __name__, url_prefix="/api/stats")


@stats_bp.route("", methods=["GET"])
def get_stats():
    db = current_app.extensions.get("db")
    total_articles = 0
    total_products = 0
    source_breakdown = {}

    if db is not None:
        from pipeline.storage import ArticleRow, ProductRow
        from sqlalchemy import func

        total_articles = (
            db.query(func.count(ArticleRow.id)).filter(ArticleRow.is_deleted == False).scalar() or 0
        )
        total_products = (
            db.query(func.count(ProductRow.id)).filter(ProductRow.is_deleted == False).scalar() or 0
        )
        rows = (
            db.query(ArticleRow.source, func.count(ArticleRow.id))
            .filter(ArticleRow.is_deleted == False)
            .group_by(ArticleRow.source)
            .all()
        )
        source_breakdown = {source: count for source, count in rows}

    return jsonify({
        "total_articles": total_articles,
        "total_products": total_products,
        "source_breakdown": source_breakdown,
    })
