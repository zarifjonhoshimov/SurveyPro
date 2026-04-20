from datetime import datetime

from flask import Blueprint, flash, redirect, render_template, request, url_for

from .forms import ContactForm, SubscribeForm

main_bp = Blueprint('main', __name__)


@main_bp.app_context_processor
def inject_now() -> dict:
    return {'current_year': datetime.utcnow().year}


@main_bp.route('/')
def home():
    subscribe_form = SubscribeForm()
    return render_template('index.html', subscribe_form=subscribe_form)


@main_bp.route('/about')
def about():
    return render_template('about.html')


@main_bp.route('/pricing')
def pricing():
    return render_template('pricing.html')


@main_bp.route('/contact', methods=['GET', 'POST'])
def contact():
    form = ContactForm(request.form if request.method == 'POST' else None)
    if request.method == 'POST':
        if form.validate():
            flash('Спасибо! Ваше сообщение отправлено. Мы свяжемся с вами в ближайшее время.', 'success')
            return redirect(url_for('main.contact'))
        flash('Пожалуйста, исправьте ошибки в форме и попробуйте снова.', 'error')

    return render_template('contact.html', form=form)


@main_bp.route('/subscribe', methods=['POST'])
def subscribe():
    form = SubscribeForm(request.form)
    if form.validate():
        flash('Готово! Вы успешно подписались на обновления продукта.', 'success')
    else:
        flash('Введите корректный email для подписки.', 'error')
    return redirect(url_for('main.home'))
