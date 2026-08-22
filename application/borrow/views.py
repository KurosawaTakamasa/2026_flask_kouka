from flask import Blueprint, render_template, request, redirect, url_for
from application.borrow.forms import BorrowForm, ReturnForm
from models import db, Borrows, Books, Users
from datetime import datetime
from flask_login import login_required

# ==========================
# Blueprintの定義
# ==========================
borrow_bp = Blueprint("borrow_app", __name__, url_prefix="/borrow")


# ==========================
# ルーティングの定義
# ==========================


# 貸出中の本一覧
@borrow_bp.route("/borrowing_list")
@login_required
def list():
    # 貸出中(return_dateがNULL)の貸出記録を、利用者・本の情報と一緒に取得
    borrows = (
        db.session.query(Borrows, Users, Books)
        .join(Users, Borrows.user_id == Users.user_id)
        .join(Books, Borrows.book_id == Books.book_id)
        .filter(Borrows.return_date == None)
        .all()
    )

    # 返却フォーム作成(一覧内の返却ボタン用)
    return_form = ReturnForm()

    # 画面遷移
    return render_template("borrows/active.html", borrows=borrows, return_form=return_form)


# 本の貸出処理
@borrow_bp.route("/borrow", methods=["GET", "POST"])
@login_required
def borrow():
    # フォーム作成
    form = BorrowForm(request.form)
    # POSTのとき
    if request.method == "POST" and form.validate():
        # 入力値の取得
        user = request.form["user"]
        book = request.form["book"]

        # DB登録処理
        borrow = Borrows(user_id=user, book_id=book, borrowed_date=datetime.today())
        db.session.add(borrow)
        db.session.commit()

        # 本のデータベースから在庫数を1減らす処理
        book_record = Books.query.get(book)
        book_record.stock -= 1
        db.session.commit()

        # 画面遷移
        return redirect(url_for("borrow_app.list"))

    # GETのとき
    # 画面遷移
    return render_template("borrows/new.html", form=form)


# 返却の処理
@borrow_bp.route("/return/<int:borrow_id>", methods=["POST"])
@login_required
def return_book(borrow_id):
    # フォーム作成(CSRF検証)
    form = ReturnForm()
    if form.validate_on_submit():
        # 未返却の貸出記録だけを取得し、二重返却を防ぐ
        borrow = Borrows.query.filter_by(
            borrow_id=borrow_id, return_date=None
        ).first_or_404()
        # 返却日を現在の日付に設定
        borrow.return_date = datetime.today()

        # 返却された本の在庫を1加算する処理
        book_record = Books.query.get(borrow.book_id)
        book_record.stock += 1
        # 返却処理と在庫更新をまとめてDBへ反映
        db.session.commit()

    # 画面遷移
    return redirect(url_for("borrow_app.list"))


# 貸出履歴を表示する
@borrow_bp.route("/history")
@login_required
def history():
    # 貸出履歴を取得する
    borrows = (
        db.session.query(Borrows, Users, Books)
        .join(Users, Borrows.user_id == Users.user_id)
        .join(Books, Borrows.book_id == Books.book_id)
    )

    # 返却済みのもの(返却日に日付が入っているもの)のみ抽出
    borrowed = borrows.filter(Borrows.return_date != None).all()

    # 画面遷移
    return render_template("borrows/history.html", borrowed=borrowed)
