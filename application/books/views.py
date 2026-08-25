from flask import Blueprint, render_template, request, redirect, url_for, flash
from application.books.forms import BookForm, GenreForm, DeleteForm
from models import db, Books, Borrows, Genre
from flask_login import login_required

# ==========================
# Blueprintの定義
# ==========================
books_bp = Blueprint("books_app", __name__, url_prefix="/books")


# ==========================
# ルーティングの定義
# ==========================


# 本の一覧
@books_bp.route("/list")
@login_required
def list():
    # 全本取得
    books = Books.query.all()
    # 削除フォーム作成(一覧内の削除ボタン用)
    delete_form = DeleteForm()
    # 画面遷移
    return render_template("books/list.html", books=books, delete_form=delete_form)


# ジャンルの一覧
@books_bp.route("/genre_list")
@login_required
def genre_list():
    # 全ジャンル取得
    genres = Genre.query.all()
    # 削除フォーム作成(一覧内の削除ボタン用)
    delete_form = DeleteForm()
    # 画面遷移
    return render_template(
        "books/genre_list.html", genres=genres, delete_form=delete_form
    )


# 本の登録
@books_bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    # フォーム作成
    form = BookForm(request.form)
    # POSTのとき
    if request.method == "POST" and form.validate():
        # 入力値の取得
        title = request.form["title"]
        author = request.form["author"]
        genre = request.form["genre_id"]
        stock = request.form["stock"]

        # 本のDB登録処理
        book = Books(title=title, author=author, genre_id=genre, stock=stock)
        db.session.add(book)
        db.session.commit()

        # 画面遷移
        return redirect(url_for("books_app.list"))

    # GETのとき
    # 画面遷移
    return render_template("books/new.html", form=form)


# ジャンルの登録
@books_bp.route("/create_genre", methods=["GET", "POST"])
@login_required
def create_genre():
    # フォーム作成
    form = GenreForm(request.form)
    # POSTのとき
    if request.method == "POST" and form.validate():
        # 入力値の取得
        name = request.form["name"]

        # 本のDB登録処理
        genre = Genre(name=name)
        db.session.add(genre)
        db.session.commit()

        # 画面遷移
        return redirect(url_for("books_app.genre_list"))

    # GETのとき
    # 画面遷移
    return render_template("books/new_genre.html", form=form)


# 本の更新
@books_bp.route("/update/<int:book_id>", methods=["POST", "GET"])
@login_required
def update(book_id):
    # データベースからbook_idに一致するユーザーを取得
    book = Books.query.get_or_404(book_id)
    # フォーム作成
    form = BookForm(request.form)
    # POSTのとき
    if request.method == "POST" and form.validate():
        # 入力値の取得
        book.title = request.form["title"]
        book.author = request.form["author"]
        book.genre_id = request.form["genre_id"]
        book.stock = request.form["stock"]
        # DB更新処理
        db.session.commit()
        # 画面遷移
        return redirect(url_for("books_app.list"))
    # GETのとき
    # 画面遷移
    elif request.method == "GET":
        # GET時: bookの値をそのままフォームの初期値にする
        form = BookForm(obj=book)

    return render_template("books/update.html", book=book, form=form)


# ジャンルの更新
@books_bp.route("/update_genre/<int:genre_id>", methods=["POST", "GET"])
@login_required
def update_genre(genre_id):
    # データベースからgenre_idに一致するジャンルを取得
    genre = Genre.query.get_or_404(genre_id)
    # フォーム作成
    form = GenreForm(request.form)
    # POSTのとき
    if request.method == "POST" and form.validate():
        # 入力値の取得
        genre.name = request.form["name"]
        # DB更新処理
        db.session.commit()
        # 画面遷移
        return redirect(url_for("books_app.genre_list"))
    # GETのとき
    elif request.method == "GET":
            # GET時: ジャンルの値をそのままフォームの初期値にする
            form = GenreForm(obj=genre)
    # 画面遷移
    return render_template("books/genre_update.html", genre=genre, form=form)


# 本の削除
@books_bp.route("/delete/<int:book_id>", methods=["POST"])
@login_required
def delete(book_id):
    # フォーム作成(CSRF検証)
    form = DeleteForm()
    if form.validate_on_submit():
        # データベースからbook_idに一致する本を取得
        book = Books.query.get_or_404(book_id)
        # DB削除処理
        db.session.delete(book)
        db.session.commit()
    # 画面遷移
    return redirect(url_for("books_app.list"))


# ジャンルの削除
@books_bp.route("/genre_delete/<int:genre_id>", methods=["POST"])
@login_required
def delete_genre(genre_id):
    # フォーム作成(CSRF検証)
    form = DeleteForm()
    if form.validate_on_submit():
        # データベースからgenre_idに一致するジャンルを取得
        genre = Genre.query.get_or_404(genre_id)

        # 本で使用中のジャンルは削除しない
        used_book = Books.query.filter_by(genre_id=genre_id).first()
        if used_book:
            flash(f"「{genre.name}」は本に使用されているため削除できません")
            return redirect(url_for("books_app.genre_list"))

        # DB削除処理
        db.session.delete(genre)
        db.session.commit()
        flash(f"「{genre.name}」を削除しました")
    # 画面遷移
    return redirect(url_for("books_app.genre_list"))


# 本の在庫を確認するカスタムフィルター
@books_bp.app_template_filter("check_stock")
def check_stock_filter(stock):
    if stock > 0:
        return stock
    else:
        return "在庫なし"

