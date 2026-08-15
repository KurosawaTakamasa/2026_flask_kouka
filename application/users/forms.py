from flask_wtf import FlaskForm
from wtforms.fields import StringField, EmailField, PasswordField, SubmitField
from wtforms.validators import DataRequired, Email, EqualTo, Length, ValidationError
from models import Users

# ===============================
# Formクラス
# ===============================


# ユーザー情報クラス
class UserForm(FlaskForm):
    # 編集時、自分自身のメールアドレスを重複エラーから除外するためのID
    def __init__(self, *args, **kwargs):
        self.user_id = kwargs.pop("user_id", None)
        super().__init__(*args, **kwargs)

    # 利用者名: 文字列入力
    name = StringField(
        "利用者名: ",
        validators=[DataRequired("名前は必須入力です")],
        render_kw={"placeholder": "(例)大原 太郎"},
    )

    # メールアドレス: メールアドレス入力
    email = EmailField(
        "メールアドレス",
        validators=[
            DataRequired("メールアドレスは必須です"),
            Email("メールアドレスのフォーマットではありません"),
        ],
    )

    # 登録ボタン
    submit = SubmitField("登録")

    def validate_email(self, email):
        existing_user = Users.query.filter_by(email=email.data).first()
        if existing_user and existing_user.user_id != self.user_id:
            raise ValidationError("そのメールアドレスは既に使用されています")


# 利用者の削除確認クラス
class DeleteForm(FlaskForm):
    # 削除ボタン
    submit = SubmitField("削除")
