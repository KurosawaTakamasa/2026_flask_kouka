from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from flask_login import UserMixin

#Flask-SQLAlchemyの生成
db = SQLAlchemy()

#==================
#モデル
#==================

#usersテーブル
class Users(db.Model):
    #テーブル名
    __tablename__ = 'users'
    
    #カラム定義
    #利用者ID(PK, 連番付与)
    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    #利用者名(NULL許可しない)
    name = db.Column(db.String(50), nullable=False)
    
    #メールアドレス
    email = db.Column(db.String(100), nullable=False, unique=True)
    
#genreテーブル
class Genre(db.Model):
    #テーブル名
    __tablename__ = 'genre'
    
    #カラム定義
    #ジャンルID(PK, 連番付与)
    genre_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    #ジャンル名(NULL許可しない)
    name = db.Column(db.String(50), nullable=False, unique=True)

#booksテーブル
class Books(db.Model):
    #テーブル名
    __tablename__ = 'books'
    
    #カラム定義
    #本ID(PK, 連番付与)
    book_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    #タイトル(NULL許可しない)
    title = db.Column(db.String(100), nullable=False)
    
    #著者
    author = db.Column(db.String(50), nullable=False)
    
    #ジャンルID
    genre_id = db.Column(db.Integer, db.ForeignKey('genre.genre_id'), nullable=False)

    #在庫冊数
    stock = db.Column(db.Integer, nullable=False, default=0)
    
    #リレーションシップ: Genreオブジェクトを取得できるようにする
    genre = db.relationship('Genre', backref='books')

#borrowsテーブル
class Borrows(db.Model):
    #テーブル名
    __tablename__ = 'borrows'
    
    #カラム定義
    
    #貸出ID(PK, 連番付与)
    borrow_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    #利用者ID(FK)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id'), nullable=False)
    
    #本ID(FK)
    book_id = db.Column(db.Integer, db.ForeignKey('books.book_id'), nullable=False)
    
    #貸出日
    borrowed_date = db.Column(db.DateTime, nullable=False)
    
    #返却日(NULLなら貸出中)
    return_date = db.Column(db.DateTime, nullable=True)

#管理者テーブル
class Admins(UserMixin, db.Model):
    #テーブル名
    __tablename__ = 'admins'
    
    #カラム定義
    #管理者ID(PK, 連番付与)
    admin_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    
    #管理者名(NULL許可しない)
    name = db.Column(db.String(50), nullable=False)
    
    #ログインID
    login_id = db.Column(db.String(50), nullable=False, unique=True)
    
    #パスワード
    password = db.Column(db.String(120), nullable=False)
    
    #パスワードをハッシュ化して設定する
    def set_password(self, password):
        self.password = generate_password_hash(password)
        
    #入力されたパスワードをハッシュ化されたパスワードの比較
    def check_password(self, password):
        return check_password_hash(self.password, password)
    
    def get_id(self):
        return str(self.admin_id)
