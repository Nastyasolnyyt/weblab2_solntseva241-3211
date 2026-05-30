from flask import Flask, request, render_template

app = Flask(__name__)

@app.route('/', methods=['GET','POST'])
def home():
    url_params = request.args
    headers = request.headers
    cookies = request.cookies
    form_data = None 

    if request.method == 'POST':
        form_data = request.form

    return render_template('index.html', url_params=url_params, headers=headers, cookies=cookies, form_data=form_data)
 
@app.route('/phone', methods=['GET','POST'])
def phone_check():
    error_message = None
    success_message = None
    if request.method == 'POST':
        print('ФОРМА ОТПРАВЛЕНА!')
        phone_input = request.form.get('phone_number', '')
        chars = "0123456789 ()-.+"

        check1_invalidchar = False
        for i in phone_input:
            if i not in chars:
                check1_invalidchar = True
                break
        if check1_invalidchar:
            error_message = "Недопустимый ввод. В номере телефона встречаются недопустимые символы."
        else:
            digits = "".join([i for i in phone_input if i.isdigit()])
            if phone_input.startswith('+7') or phone_input.startswith('8'):
               total_len = 11
            else:
                total_len = 10

            if len(digits) != total_len:
                error_message = "Недопустимый ввод. Неверное количество цифр."
            else:
                if len(digits) == 10:
                    clean_number = "8" + digits
                else:
                    clean_number = "8" + digits[1:]
                success_message = f"{clean_number[0]}-{clean_number[1:4]}-{clean_number[4:7]}-{clean_number[9:13]}"
    return render_template('phone.html', error=error_message,success=success_message)
if __name__ == '__main__':
    app.run(debug=True)
 