from flask import Blueprint, render_template, request, redirect, url_for, flash, g
from application.admins.forms import AdminForm, LoginForm, PasswordChangeForm
from models import db, Admins
from flask_login import login_user, logout_user, login_required
from werkzeug.security import generate_password_hash

#==========================
#Blueprintの定義
#==========================
admins_bp = Blueprint('admins_app', __name__, url_prefix='/admins')

#==========================
#ルーティングの定義
#==========================

#登録
@admins_bp.route('/create', methods=['GET', 'POST'])
def create():
    #フォーム作成
    form = AdminForm(request.form)
    #POSTのとき
    if request.method == 'POST' and form.validate():
        #入力値の取得
        name = request.form['name']
        login_id = request.form['login_id']
        password = request.form['password']
        
        #モデルを生成
        admins = Admins(name=name, login_id=login_id, password=password )
        
        #パスワードをハッシュ化
        admins.set_password(password)
        
        #登録処理
        db.session.add(admins)
        db.session.commit()
        
        #フラッシュメッセージ
        flash('管理者を登録しました')
        
        #画面遷移
        return redirect(url_for('admins_app.login'))
    
    #GETのとき
    #画面遷移
    return render_template('admins/new.html', form=form)

#ログイン
@admins_bp.route("", methods=["GET", "POST"])
def login():
    #Formインスタンス生成
    form = LoginForm()
    if form.validate_on_submit():
        #データ入力取得
        login_id = form.login_id.data
        password = form.password.data
        #対象User取得
        admin = Admins.query.filter_by(login_id=login_id).first()
        #認証判定
        if admin is not None and admin.check_password(password):
            #成功
            #引数として渡されたuserオブジェクトを使用して、ユーザーをログイン状態にする
            login_user(admin)           
            #グローバル変数「g」にユーザー情報を格納
            g.admin = admin            
            #画面遷移
            return redirect(url_for('home'))
        #失敗
        flash('認証失敗です')
    
    #GETのとき
    #画面遷移
    return render_template('admins/login_form.html', form=form)


#ログアウト
@admins_bp.route('/logout', methods=["POST", "GET"])
@login_required
def logout():
    #現在ログインしているユーザーをログアウトする
    logout_user()
    #フラッシュメッセージ
    flash('ログアウトしました')
    #画面遷移
    return redirect(url_for('admins_app.login'))

#ログイン中のユーザー情報を表示する関数
@admins_bp.route('/profile')
@login_required
def profile():
    #ログイン中のユーザー情報を取得
    admin = g.admin
    #画面遷移
    return render_template('admins/profile.html', admin=admin)

#パスワード変更処理
@admins_bp.route('/change_password', methods=['GET', 'POST'])
@login_required
def change_password():
    #フォーム作成
    form = PasswordChangeForm(request.form)
    #POSTのとき
    if request.method == 'POST' and form.validate():
        #入力値の取得
        current_password = request.form['current_password']
        new_password = request.form['new_password']
        
        #ログイン中のユーザー情報を取得
        admin = g.admin
        
        #入力された現在のパスワードが正しくない場合
        if not admin.check_password(current_password):
            flash('現在のパスワードが正しくありません')
            return redirect(url_for('admins_app.change_password'))
        
        #パスワードをハッシュ化して設定する
        admin.set_password(new_password)
        
        #DB更新処理
        db.session.commit()
        
        #フラッシュメッセージ
        flash('パスワードを変更しました')
        
        #画面遷移
        return redirect(url_for('admins_app.profile'))
    
    #GETのとき
    #画面遷移
    return render_template('admins/change_password.html', form=form)
