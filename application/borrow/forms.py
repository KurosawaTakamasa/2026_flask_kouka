from flask_wtf import FlaskForm
from wtforms import Form
from wtforms.fields import SubmitField
from wtforms_sqlalchemy.fields import QuerySelectField
from models import db, Books, Users, Borrows


# ===============================
# 選択肢となる本のデータを取得する関数
# ===============================
def choice_books():
    return Books.query.filter(Books.stock > 0).all()


# ===============================
# 選択肢となる利用者のデータを取得する関数
# ===============================
def choice_users():
    return Users.query.all()


# ===============================
# Formクラス
# ===============================


# 貸出する本の入力用クラス
class BorrowForm(Form):
    # 利用者名: 選択肢から選ぶ
    user = QuerySelectField(
        "利用者",
        query_factory=choice_users,
        get_label="name",
        blank_text="--利用者を選択してください--",
    )

    # 本の選択: 選択肢から選ぶ
    book = QuerySelectField(
        "貸出可能な本",
        query_factory=choice_books,
        get_label="title",
        blank_text="--本を選択してください--",
    )

    # 登録ボタン
    submit = SubmitField("貸出")


# 返却確認クラス
class ReturnForm(FlaskForm):
    # 返却ボタン
    submit = SubmitField("返却")
