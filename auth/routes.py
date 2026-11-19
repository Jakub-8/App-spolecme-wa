from flask import render_template, request, session, redirect, url_for
from . import auth_bp
from data_uzivatele import uzivatele
from .auth_service import AuthService


auth = AuthService(uzivatele)


@auth_bp.route('/login',methods=['GET','POST'])
def login():
    chyba = None
    session.clear()  # Vyčištění přihlášení - dočasně

    if request.method == 'POST':
        email = request.form.get("username", "")
        password = request.form.get("password", "")

        uzivatel = auth.prihlas(email, password)

        if uzivatel is not None:
            session.clear()
            session["uzivatel_id"] = uzivatel.id
            session["uzivatel_jmeno"] = uzivatel.jmeno
            session["uzivatel_role"] = uzivatel.id

            return redirect(url_for('index'))
        chyba = "Nesprávný e-mail nebo heslo"

    return render_template('auth/login.html', chyba = chyba)

@auth_bp.route('/profil')
def profil():
    if session.get("uzivatel_id") is None:
        return redirect(url_for('auth.login'))
    return render_template('auth/profil.html')

@auth_bp.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('auth.login'))
