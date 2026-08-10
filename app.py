from flask import Flask, render_template, g, url_for
from flask_migrate import Migrate
from models import db, Users, Admins
from flask_login import LoginManager, current_user

# =======================
# Flaskの設定
# =======================
# インスタンス生成
app = Flask(__name__)
# 設定ファイル読み込み
app.config.from_object("config.Config")
# dbとFlaskとの紐づけ
db.init_app(app)
# マイグレーションとの紐づけ(Flaskとdb)
migrate = Migrate(app, db)
# シークレットキーの設定
app.config["SECRET_KEY"] = "my-key"
# LoginManagerインスタンス
login_manager = LoginManager()
# LoginManagerとFlaskとの紐づけ
login_manager.init_app(app)
# 未認証のユーザーがアクセスしようとした際に、
# リダイレクトされる関数名を設定
login_manager.login_view = "admins_app.login"


@login_manager.user_loader
def load_user(admin_id):
    return Admins.query.get(int(admin_id))


# =======================
# Blueprintの登録
# =======================
from application.users.views import users_bp
from application.books.views import books_bp
from application.borrow.views import borrow_bp
from application.admins.views import admins_bp

app.register_blueprint(users_bp)
app.register_blueprint(books_bp)
app.register_blueprint(borrow_bp)
app.register_blueprint(admins_bp)


# =======================
# ルーティングの定義
# =======================


@app.before_request
def before_request():
    g.admin = current_user


@app.route("/")
def home():
    return render_template("home.html")


# =======================
# アクセス拒否のメッセージ変更
# =======================
login_manager.init_app(app)
login_manager.login_message = "認証していません: ログインしてください"
login_manager.login_view = "admins_app.login"


# =======================
# エラーハンドリング
# =======================
@app.errorhandler(404)
def show_404_page(error):
    msg = error.description
    print("エラー内容: ", msg)
    return render_template("errors/404.html"), 404


# ========================
# 実行
# ========================
if __name__ == "__main__":
    app.run(debug=True)
