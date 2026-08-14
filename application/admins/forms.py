from flask_wtf import FlaskForm
from wtforms.fields import StringField, PasswordField, SubmitField
from wtforms.validators import DataRequired, EqualTo, Length, ValidationError
from models import Admins

# ===============================
# Formクラス
# ===============================


# 管理者入力クラス
class AdminForm(FlaskForm):
    # 管理者名: 文字列入力
    name = StringField(
        "管理者名: ",
        validators=[DataRequired("名前は必須入力です")],
        render_kw={"placeholder": "(例)大原 太郎"},
    )

    # ログインID
    login_id = StringField(
        "ログインID: ",
        validators=[DataRequired("ログインIDは必須入力です")],
        render_kw={"placeholder": "(例)ohara"},
    )

    # パスワード: パスワード入力
    password = PasswordField(
        "パスワード: ",
        validators=[
            Length(min=1, max=20, message="パスワードは1文字以上20文字以内です"),
            EqualTo("confirm_password", message="パスワードが一致しません"),
        ],
    )

    # 確認用: パスワード入力
    confirm_password = PasswordField("パスワード確認: ")

    # 登録ボタン
    submit = SubmitField("登録")

    # カスタムバリデータ
    def validate_password(self, password):
        has_alpha = any(c.isalpha() for c in password.data)
        has_digit = any(c.isdigit() for c in password.data)
        has_symbol = any(c in "!@#^&*()_%" for c in password.data)
        if not (has_alpha and has_digit and has_symbol):
            raise ValidationError(
                "パスワードには【英数字と記号: !@#^&*()_%】を含める必要があります"
            )

    def validate_login_id(self, login_id):
        existing_user = Admins.query.filter_by(login_id=login_id.data).first()
        if existing_user:
            raise ValidationError("そのログインIDは既に使用されています")


# ログイン用入力クラス
class LoginForm(FlaskForm):
    # ログインID
    login_id = StringField(
        "ログインID: ",
        validators=[DataRequired("ログインIDは必須入力です")],
        render_kw={"placeholder": "(例)ohara"},
    )

    # パスワード
    password = PasswordField(
        "パスワード",
        validators=[
            Length(min=4, max=20, message="パスワードの長さは4文字以上20文字以内です")
        ],
    )

    # ボタン
    submit = SubmitField("ログイン")


# パスワード変更
class PasswordChangeForm(FlaskForm):
    # 現在のパスワード
    current_password = PasswordField(
        "現在のパスワード: ",
        validators=[DataRequired("現在のパスワードは必須入力です")],
    )

    # 新しいパスワード
    new_password = PasswordField(
        "新しいパスワード: ",
        validators=[
            Length(
                min=4, max=20, message="新しいパスワードの長さは4文字以上20文字以内です"
            ),
            EqualTo("confirm_new_password", message="新しいパスワードが一致しません"),
        ],
    )

    # 確認用: 新しいパスワード入力
    confirm_new_password = PasswordField("新しいパスワード確認: ")

    # カスタムバリデータ
    def validate_password(self, password):
        has_alpha = any(c.isalpha() for c in password.data)
        has_digit = any(c.isdigit() for c in password.data)
        has_symbol = any(c in "!@#^&*()_%" for c in password.data)
        if not (has_alpha and has_digit and has_symbol):
            raise ValidationError(
                "パスワードには【英数字と記号: !@#^&*()_%】を含める必要があります"
            )

    # ボタン
    submit = SubmitField("変更")
