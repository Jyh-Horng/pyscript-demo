from pyscript import document, when, window


def split_bill(total, people):
    """計算規則：每人平均，除不盡的零頭由第一位多付。"""
    each = total // people
    extra = total % people
    if extra == 0:
        return f"每人{each}元"
    return f"每人{each}元，第一位多付{extra}元"


def read_number(selector):
    """讀取輸入框，不是正整數就回傳0。"""
    text = document.querySelector(selector).value.strip()
    return int(text) if text.isdigit() else 0


@when("click", "#calculate")
def show_result(event):
    total = read_number("#total")
    people = read_number("#people")
    if total < 1 or people < 1:
        document.querySelector("#result").textContent = "請輸入大於0的整數"
        return
    text = split_bill(total, people)
    document.querySelector("#result").textContent = text
    window.localStorage.setItem("split-bill-last", text)


# Python準備好後，才開放按鈕
button = document.querySelector("#calculate")
button.textContent = "計算"
button.disabled = False
document.querySelector("#last").textContent = window.localStorage.getItem("split-bill-last") or "無"
seconds = round(window.performance.now() / 1000, 1)
document.querySelector("#status").textContent = f"本次載入時間：{seconds}秒"
