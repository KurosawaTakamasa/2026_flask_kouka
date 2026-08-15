from flask_wtf import FlaskForm
from wtforms import (
    StringField,
    SelectField,
    IntegerField,
    SubmitField,
)
from wtforms.validators import DataRequired, InputRequired, NumberRange
from models import Books, Genre

# ============================
# Formクラス
# ============================


# 本情報入力クラス
class BookForm(FlaskForm):

    # ジャンルの選択肢を生成する
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.genre_id.choices = [(g.genre_id, g.name) for g in Genre.query.all()]

    # 本のタイトル: 文字列入力
    title = StringField(
        "タイトル: ",
        validators=[DataRequired("タイトルは必須入力です")],
        render_kw={"placeholder": "(例)Python入門"},
    )

    # 著者名: 文字列入力
    author = StringField(
        "著者名: ",
        validators=[DataRequired("著者名は必須入力です")],
        render_kw={"placeholder": "(例)大原 太郎"},
    )

    # ジャンル: ドロップダウン
    genre_id = SelectField("ジャンル: ")

    # 在庫冊数
    stock = IntegerField(
        "在庫冊数: ",
        validators=[
            InputRequired("在庫冊数は必須入力です"),
            NumberRange(min=0, message="在庫冊数は0以上を入力してください"),
        ],
        render_kw={"placeholder": "(例)10"},
    )

    # 登録ボタン
    submit = SubmitField("登録")


# ジャンル入力クラス
class GenreForm(FlaskForm):
    # ジャンル: 文字列入力
    name = StringField("ジャンル: ", 
                    validators=[DataRequired("ジャンル名は必須入力です")],
                    render_kw={"placeholder": "(例)小説"})

    # 登録ボタン
    submit = SubmitField("登録")


# 本の削除確認クラス
class DeleteForm(FlaskForm):
    # 削除ボタン
    submit = SubmitField("削除")
