import math
from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = b'_5#y2L"F4Q8z\n\xec]/'


@app.route('/', methods=['GET', 'POST'])
def index():
    """
    Основная страница приложения.
    Обрабатывает GET-запросы для отображения формы и POST-запросы для расчета площади.
    """
    area = None
    if request.method == 'POST':
        side_a_str = request.form.get('side_a')
        side_b_str = request.form.get('side_b')
        side_c_str = request.form.get('side_c')

        try:
            a = float(side_a_str)
            b = float(side_b_str)
            c = float(side_c_str)

            if a <= 0 or b <= 0 or c <= 0:
                flash('Стороны треугольника должны быть положительными числами.', 'error')
                return render_template('index.html', area=area, a=side_a_str, b=side_b_str, c=side_c_str)

            if not (a + b > c and a + c > b and b + c > a):
                flash('Такой треугольник не существует (нарушено неравенство треугольника).', 'error')
                return render_template('index.html', area=area, a=side_a_str, b=side_b_str, c=side_c_str)

            s = (a + b + c) / 2

            try:
                area = math.sqrt(s * (s - a) * (s - b) * (s - c))
                flash(f'Площадь треугольника: {area:.2f}',
                      'success')
            except ValueError:
                flash('Ошибка при вычислении площади. Проверьте введенные данные.', 'error')

        except ValueError:
            flash('Пожалуйста, введите корректные числовые значения для сторон.', 'error')
        except Exception as e:
            flash(f'Произошла непредвиденная ошибка: {e}', 'error')

    return render_template('index.html', area=area, a=request.form.get('side_a', ''), b=request.form.get('side_b', ''),
                           c=request.form.get('side_c', ''))


if __name__ == '__main__':
    app.run(
        debug=True)  # debug=True позволяет автоматически перезагружать сервер при изменениях и показывает отладочную информацию