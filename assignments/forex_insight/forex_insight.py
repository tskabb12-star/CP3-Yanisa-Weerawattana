from datetime import datetime, timedelta
from statistics import linear_regression, mean
from math import isfinite
from tkinter import *
from tkinter import ttk, messagebox

from currency_converter import CurrencyConverter, RateNotFoundError


# ==================== Configuration ====================

c = CurrencyConverter()

# จัดเก็บสกุลเงินและเรียงลำดับ A-Z
currency_list = sorted(c.currencies)


# ==================== Functions ====================

# แปลงสกุลเงิน
def convert_currency(amount, from_currency, to_currency, target_date):
    result = c.convert(
        amount, from_currency, to_currency, date=target_date
    )
    return round(result, 2)


# ดึงอัตราแลกเปลี่ยนต่อ 1 หน่วย
def get_historical_rate(from_currency, to_currency, target_date):
    result = c.convert(
        1, from_currency, to_currency, date=target_date
    )
    return result


# ดึงข้อมูลอัตราแลกเปลี่ยนย้อนหลัง 30 วัน
def get_historical_rates(from_currency, to_currency, end_date, days=30):

    rate_list = []

    start_date = end_date - timedelta(days=days - 1)

    while start_date <= end_date:
        try:
            rate = get_historical_rate(
                from_currency, to_currency, start_date
            )

            rate_list.append(rate)

        except RateNotFoundError:
            pass

        start_date += timedelta(days=1)

    return rate_list


# ทำนายค่าเงินด้วย Linear Regression
def predict_currency(rate_list):

    days = list(range(1, len(rate_list) + 1))

    slope, intercept = linear_regression(days, rate_list)

    next_day = len(rate_list) + 1

    predicted_rate = slope * next_day + intercept

    return predicted_rate


# ล้างผลลัพธ์ทั้งหมด
def clear_result():

    label_result.config(text="")
    label_rate.config(text="")
    label_date_result.config(text="")

    label_average.config(text="")
    label_highest.config(text="")
    label_lowest.config(text="")

    label_prediction.config(text="")
    label_change.config(text="")


# คำนวณและวิเคราะห์อัตราแลกเปลี่ยน
def calculate():

    clear_result()

    try:
        # รับข้อมูลจากผู้ใช้งาน
        amount = float(entry_amount.get())
        from_currency = combo_from.get()
        to_currency = combo_to.get()
        date_input = entry_date.get().strip()

        # ตรวจสอบจำนวนเงิน
        if not isfinite(amount) or amount <= 0:
            messagebox.showwarning(
                "Warning",
                "กรุณากรอกจำนวนเงินมากกว่า 0"
            )
            return

        # ตรวจสอบสกุลเงิน
        if from_currency == to_currency:
            messagebox.showwarning(
                "Warning",
                "กรุณาเลือกสกุลเงินที่แตกต่างกัน"
            )
            return

        # ตรวจสอบวันที่
        if date_input == "":
            target_date = min(
                c.bounds[from_currency][1],
                c.bounds[to_currency][1]
            )

        else:
            target_date = datetime.strptime(
                date_input, "%Y-%m-%d"
            ).date()

        # แปลงสกุลเงิน
        result = convert_currency(
            amount, from_currency, to_currency, target_date
        )

        # ดึงอัตราแลกเปลี่ยนต่อ 1 หน่วย
        rate = get_historical_rate(
            from_currency, to_currency, target_date
        )

        # แสดงผลการแปลงสกุลเงิน
        label_result.config(
            text=f"{result:,.2f} {to_currency}"
        )

        label_rate.config(
            text=f"1 {from_currency} = {rate:,.4f} {to_currency}"
        )

        label_date_result.config(
            text=f"Exchange Rate Date: {target_date}"
        )

        # ดึงข้อมูลย้อนหลัง 30 วัน
        rate_list = get_historical_rates(
            from_currency, to_currency, target_date
        )

        # ตรวจสอบจำนวนข้อมูล
        if len(rate_list) < 2:
            label_prediction.config(
                text="Insufficient Data"
            )
            return

        # คำนวณค่าเฉลี่ย
        average_rate = mean(rate_list)

        # คำนวณค่าสูงสุดและต่ำสุด
        highest_rate = max(rate_list)
        lowest_rate = min(rate_list)

        # ทำนายอัตราแลกเปลี่ยน
        predicted_rate = predict_currency(rate_list)

        # แสดงผลข้อมูลทางสถิติ
        label_average.config(
            text=f"Average Rate: {average_rate:,.4f}"
        )

        label_highest.config(
            text=f"Highest Rate: {highest_rate:,.4f}"
        )

        label_lowest.config(
            text=f"Lowest Rate: {lowest_rate:,.4f}"
        )

        # ตรวจสอบผลการทำนาย
        if predicted_rate <= 0:
            label_prediction.config(
                text="Forecast Unavailable"
            )
            return

        # คำนวณเปอร์เซ็นต์การเปลี่ยนแปลง
        percentage_change = (
            (predicted_rate - rate) / rate
        ) * 100

        # กำหนดสีตามแนวโน้มค่าเงิน
        if percentage_change > 0:
            color = "#16A34A"
            trend = "▲"

        elif percentage_change < 0:
            color = "#DC2626"
            trend = "▼"

        else:
            color = "#64748B"
            trend = "—"

        # แสดงผลการทำนาย
        label_prediction.config(
            text=f"Predicted Rate: {predicted_rate:,.4f}"
        )

        label_change.config(
            text=f"{trend} {percentage_change:+.2f}%",
            fg=color
        )

    except RateNotFoundError:
        messagebox.showerror(
            "Error",
            "ไม่พบข้อมูลอัตราแลกเปลี่ยนในวันที่เลือก\n"
            "กรุณาลองเลือกวันอื่น"
        )

    except ValueError:
        messagebox.showerror(
            "Error",
            "กรุณากรอกจำนวนเงินเป็นตัวเลข\n"
            "และกรอกวันที่ในรูปแบบ YYYY-MM-DD"
        )


# สลับสกุลเงินต้นทางและปลายทาง
def swap_currency():

    from_currency = combo_from.get()
    to_currency = combo_to.get()

    combo_from.set(to_currency)
    combo_to.set(from_currency)

    clear_result()


# ล้างข้อมูลและคืนค่าเริ่มต้น
def clear_data():

    entry_amount.delete(0, END)
    entry_date.delete(0, END)

    combo_from.set("USD")
    combo_to.set("THB")

    clear_result()

    entry_amount.focus()


# ==================== Main Window ====================

main_window = Tk()
main_window.title("Currency Converter")
main_window.geometry("500x800")
main_window.config(bg="#F8FAFC")


# ==================== Title ====================

label_title = Label(
    main_window,
    text="Currency Converter",
    font=("Arial", 22, "bold"),
    bg="#F8FAFC",
    fg="#1E293B"
)
label_title.pack(pady=20)


# ==================== Amount ====================

label_amount = Label(
    main_window,
    text="Amount",
    font=("Arial", 12),
    bg="#F8FAFC"
)
label_amount.pack()

entry_amount = Entry(
    main_window,
    font=("Arial", 14),
    width=25,
    justify="center"
)
entry_amount.pack(pady=10)


# ==================== Currency Selection ====================

currency_frame = Frame(
    main_window,
    bg="#F8FAFC"
)
currency_frame.pack(pady=10)


# ==================== From Currency ====================

label_from = Label(
    currency_frame,
    text="From",
    font=("Arial", 12),
    bg="#F8FAFC"
)
label_from.grid(row=0, column=0, pady=5)

combo_from = ttk.Combobox(
    currency_frame,
    values=currency_list,
    font=("Arial", 12),
    state="readonly",
    width=12,
    justify="center"
)
combo_from.grid(row=1, column=0)
combo_from.set("USD")


# ==================== Swap Button ====================

button_swap = Button(
    currency_frame,
    text="⇄",
    font=("Segoe UI Symbol", 18),
    bg="#DBEAFE",
    fg="#2563EB",
    activebackground="#BFDBFE",
    activeforeground="#1D4ED8",
    relief="flat",
    borderwidth=0,
    cursor="hand2",
    command=swap_currency
)
button_swap.grid(row=1, column=1, padx=15)


# ==================== To Currency ====================

label_to = Label(
    currency_frame,
    text="To",
    font=("Arial", 12),
    bg="#F8FAFC"
)
label_to.grid(row=0, column=2, pady=5)

combo_to = ttk.Combobox(
    currency_frame,
    values=currency_list,
    font=("Arial", 12),
    state="readonly",
    width=12,
    justify="center"
)
combo_to.grid(row=1, column=2)
combo_to.set("THB")


# ==================== Date ====================

label_date = Label(
    main_window,
    text="Date (YYYY-MM-DD)",
    font=("Arial", 12),
    bg="#F8FAFC"
)
label_date.pack(pady=5)

entry_date = Entry(
    main_window,
    font=("Arial", 14),
    width=25,
    justify="center"
)
entry_date.pack(pady=5)

label_date_hint = Label(
    main_window,
    text="Leave blank to use the latest available rate",
    font=("Arial", 9),
    bg="#F8FAFC",
    fg="#64748B"
)
label_date_hint.pack()


# ==================== Button Frame ====================

button_frame = Frame(
    main_window,
    bg="#F8FAFC"
)
button_frame.pack(pady=20)


# ==================== Convert Button ====================

button_convert = Button(
    button_frame,
    text="Convert",
    font=("Arial", 13, "bold"),
    width=12,
    bg="#2563EB",
    fg="white",
    activebackground="#1D4ED8",
    activeforeground="white",
    relief="flat",
    cursor="hand2",
    command=calculate
)
button_convert.grid(row=0, column=0, padx=5)


# ==================== Clear Button ====================

button_clear = Button(
    button_frame,
    text="Clear",
    font=("Arial", 13, "bold"),
    width=12,
    bg="#E2E8F0",
    fg="#1E293B",
    activebackground="#CBD5E1",
    relief="flat",
    cursor="hand2",
    command=clear_data
)
button_clear.grid(row=0, column=1, padx=5)


# ==================== Conversion Result ====================

label_result = Label(
    main_window,
    text="",
    font=("Arial", 22, "bold"),
    bg="#F8FAFC",
    fg="#16A34A"
)
label_result.pack(pady=5)

label_rate = Label(
    main_window,
    text="",
    font=("Arial", 12),
    bg="#F8FAFC",
    fg="#334155"
)
label_rate.pack(pady=3)

label_date_result = Label(
    main_window,
    text="",
    font=("Arial", 10),
    bg="#F8FAFC",
    fg="#64748B"
)
label_date_result.pack(pady=3)


# ==================== Separator ====================

separator = ttk.Separator(
    main_window,
    orient="horizontal"
)
separator.pack(fill="x", padx=50, pady=12)


# ==================== Statistics ====================

label_statistics = Label(
    main_window,
    text="30-Day Statistics",
    font=("Arial", 14, "bold"),
    bg="#F8FAFC",
    fg="#1E293B"
)
label_statistics.pack(pady=5)


# ค่าเฉลี่ย
label_average = Label(
    main_window,
    text="",
    font=("Arial", 12),
    bg="#F8FAFC",
    fg="#334155"
)
label_average.pack(pady=3)


# ค่าสูงสุด
label_highest = Label(
    main_window,
    text="",
    font=("Arial", 12),
    bg="#F8FAFC",
    fg="#16A34A"
)
label_highest.pack(pady=3)


# ค่าต่ำสุด
label_lowest = Label(
    main_window,
    text="",
    font=("Arial", 12),
    bg="#F8FAFC",
    fg="#DC2626"
)
label_lowest.pack(pady=3)


# ==================== Separator ====================

separator_forecast = ttk.Separator(
    main_window,
    orient="horizontal"
)
separator_forecast.pack(fill="x", padx=50, pady=12)


# ==================== Currency Forecast ====================

label_forecast = Label(
    main_window,
    text="Exchange Rate Forecast",
    font=("Arial", 14, "bold"),
    bg="#F8FAFC",
    fg="#1E293B"
)
label_forecast.pack(pady=5)


# อัตราแลกเปลี่ยนที่ทำนาย
label_prediction = Label(
    main_window,
    text="",
    font=("Arial", 14, "bold"),
    bg="#F8FAFC",
    fg="#2563EB"
)
label_prediction.pack(pady=3)


# เปอร์เซ็นต์การเปลี่ยนแปลง
label_change = Label(
    main_window,
    text="",
    font=("Arial", 13, "bold"),
    bg="#F8FAFC"
)
label_change.pack(pady=3)


# ข้อความอธิบายการทำนาย
label_disclaimer = Label(
    main_window,
    text="Linear Regression | For educational purposes only",
    font=("Arial", 9),
    bg="#F8FAFC",
    fg="#94A3B8"
)
label_disclaimer.pack(pady=8)


# ==================== Run Program ====================

entry_amount.focus()

main_window.mainloop()