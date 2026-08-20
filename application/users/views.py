from flask import Blueprint, render_template, request, redirect, url_for, flash, g
from application.users.forms import UserForm, DeleteForm
from models import db, Users
from flask_login import login_required

# ==========================
# Blueprintの定義
# ==========================
users_bp = Blueprint("users_app", __name__, url_prefix="/users")


# ==========================
# ルーティングの定義
# ==========================


# 一覧
@users_bp.route("/list")
@login_required
def list():
    # 全ユーザー取得
    users = Users.query.all()
    # 削除フォーム作成(一覧内の削除ボタン用)
    delete_form = DeleteForm()
    # 画面遷移
    return render_template("users/list.html", users=users, delete_form=delete_form)


# 登録
@users_bp.route("/create", methods=["GET", "POST"])
@login_required
def create():
    # フォーム作成
    form = UserForm(request.form)
    # POSTのとき
    if request.method == "POST" and form.validate():
        # 入力値の取得
        name = request.form["name"]
        email = request.form["email"]

        # モデルを生成
        user = Users(name=name, email=email)

        # 登録処理
        db.session.add(user)
        db.session.commit()

        # フラッシュメッセージ
        flash("ユーザーを登録しました")

        # 画面遷移
        return redirect(url_for("users_app.list"))

    # GETのとき
    # 画面遷移
    return render_template("users/new.html", form=form)


# 更新
@users_bp.route("/update/<int:user_id>", methods=["POST", "GET"])
@login_required
def update(user_id):
    # データベースからuser_idに一致するユーザーを取得
    user = Users.query.get_or_404(user_id)
    # フォーム作成(自分自身のメールアドレスを重複エラーから除外)
    form = UserForm(request.form, user_id=user_id)
    # POSTのとき
    if request.method == "POST" and form.validate():
        # 入力値の取得
        user.name = request.form["name"]
        user.email = request.form["email"]
        # DB更新処理
        db.session.commit()
        # 画面遷移
        return redirect(url_for("users_app.list"))
    # GETのとき
    elif request.method == "GET":
        # GET時: userの値をそのままフォームの初期値にする
        form = UserForm(obj=user, user_id=user_id)
    # 画面遷移
    return render_template("users/update.html", user=user, form=form)


# 削除
@users_bp.route("/delete/<int:user_id>", methods=["POST"])
@login_required
def delete(user_id):
    # フォーム作成(CSRF検証)
    form = DeleteForm()
    if form.validate_on_submit():
        # データベースからuser_idに一致するユーザーを取得
        user = Users.query.get_or_404(user_id)
        # DB削除処理
        db.session.delete(user)
        db.session.commit()
    # 画面遷移
    return redirect(url_for("users_app.list"))

