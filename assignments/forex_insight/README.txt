============================================================
Currency Converter & Exchange Rate Forecast
============================================================

A Python desktop app that converts currencies and shows how the selected exchange rate compares with the last 30 calendar days, including the selected date. It also estimates the next published rate using linear regression.

Try a conversion

1. Enter 100 in Amount. Choose USD in From and THB in To.
2. Enter 2025-04-15 in Date, or leave it blank to use the latest date shared by the two currencies in the bundled data.
3. Select Convert. The main result shows the value of 100 USD in THB. The statistics and forecast show THB per 1 USD.
4. Select ⇄ to swap currencies, then Convert again. Clear resets the form to USD → THB.

If the selected date has no published rate, the app asks you to choose another date.

Run locally

This project uses Python 3.14 with Tkinter and CurrencyConverter 0.18.24 (https://pypi.org/project/CurrencyConverter/0.18.24/). Open a terminal in the project folder and run the following commands.

python -m pip install CurrencyConverter==0.18.24
python currency_converter_forecast.py

How the analysis works

convert_currency()
    Converts the entered amount and rounds the result to two decimal places.

get_historical_rate()
    Looks up the value of one unit on a given date.

get_historical_rates()
    Collects rates in chronological order and skips missing dates.

predict_currency()
    Fits a straight line to the available rates and estimates the next observation.

The app calculates the mean, high and low from available observations only. For example, if 21 rates are available in the 30-day window, the average uses 21 values.

Python’s statistics.linear_regression() fits a line to observation numbers 1 through n. The estimate at n + 1 represents the next observation, which may fall after a weekend or holiday.

Predicted change (%) = (estimated rate − selected rate) / selected rate × 100

For example, a change from 34.00 to 34.34 THB per USD gives +1.00%. These numbers illustrate the calculation.

Limitations

The app uses the ECB reference rates bundled with CurrencyConverter. The displayed date may lag behind today. The model needs at least two observations, and its accuracy has not been evaluated. The forecast is an educational exercise.

Author

Yanisa Weerawattana (https://github.com/tskabb12-star) · Information Technology, Thai-Nichi Institute of Technology

============================================================
โปรแกรมแปลงสกุลเงินและพยากรณ์อัตราแลกเปลี่ยน
============================================================

โปรแกรมเดสก์ท็อปที่พัฒนาด้วย Python สำหรับแปลงสกุลเงินและเปรียบเทียบอัตราแลกเปลี่ยนที่เลือกกับข้อมูลย้อนหลัง 30 วันปฏิทิน โดยนับรวมวันที่เลือก โปรแกรมใช้การถดถอยเชิงเส้น (Linear Regression) เพื่อประมาณอัตราแลกเปลี่ยนครั้งถัดไป

ทดลองแปลงเงิน

1. กรอก 100 ในช่อง Amount เลือก USD ในช่อง From และ THB ในช่อง To
2. กรอก 2025-04-15 ในช่อง Date หรือเว้นว่างเพื่อใช้วันล่าสุดที่ทั้งสองสกุลเงินมีข้อมูลร่วมกันในชุดข้อมูลที่ติดมากับโปรแกรม
3. กด Convert ผลลัพธ์หลักจะแสดงว่า 100 ดอลลาร์สหรัฐคิดเป็นกี่บาท ส่วนสถิติและค่าพยากรณ์จะแสดงจำนวนบาทต่อ 1 ดอลลาร์สหรัฐ
4. กด ⇄ เพื่อสลับสกุลเงินแล้วกด Convert อีกครั้ง หากต้องการล้างข้อมูลและกลับไปใช้ USD → THB ให้กด Clear

หากวันที่เลือกไม่มีการเผยแพร่อัตราแลกเปลี่ยน โปรแกรมจะแจ้งให้เลือกวันอื่น

วิธีติดตั้งและเปิดโปรแกรม

โปรเจกต์นี้ใช้ Python 3.14 พร้อม Tkinter และ CurrencyConverter 0.18.24 (https://pypi.org/project/CurrencyConverter/0.18.24/) เปิด Terminal ในโฟลเดอร์โปรเจกต์แล้วรันคำสั่งต่อไปนี้

python -m pip install CurrencyConverter==0.18.24
python currency_converter_forecast.py

วิธีวิเคราะห์ข้อมูล

convert_currency()
    แปลงจำนวนเงินที่กรอกและปัดผลลัพธ์เป็นทศนิยม 2 ตำแหน่ง

get_historical_rate()
    ดึงอัตราแลกเปลี่ยนต่อ 1 หน่วยตามวันที่กำหนด

get_historical_rates()
    รวบรวมอัตราแลกเปลี่ยนตามลำดับเวลาและข้ามวันที่ไม่มีข้อมูล

predict_currency()
    หาเส้นแนวโน้มจากข้อมูลที่มีและประมาณค่าในลำดับถัดไป

โปรแกรมคำนวณค่าเฉลี่ย ค่าสูงสุด และค่าต่ำสุดจากวันที่มีข้อมูลเท่านั้น เช่น หากช่วง 30 วันมีข้อมูล 21 วัน โปรแกรมจะใช้ 21 ค่าในการหาค่าเฉลี่ย

ฟังก์ชัน statistics.linear_regression() ของ Python ใช้ลำดับข้อมูลตั้งแต่ 1 ถึง n เพื่อหาเส้นแนวโน้ม จากนั้นใช้ลำดับ n + 1 เพื่อประมาณค่าในครั้งถัดไปที่มีการเผยแพร่ข้อมูล ซึ่งอาจข้ามวันเสาร์ อาทิตย์ หรือวันหยุด

การเปลี่ยนแปลงที่คาดการณ์ (%) = (อัตราที่พยากรณ์ − อัตรา ณ วันที่เลือก) / อัตรา ณ วันที่เลือก × 100

ตัวอย่างสมมติ หากอัตราที่เลือกอยู่ที่ 34.00 บาทต่อดอลลาร์ และค่าพยากรณ์อยู่ที่ 34.34 บาทต่อดอลลาร์ โปรแกรมจะแสดง +1.00%

ข้อจำกัด

โปรแกรมใช้อัตราอ้างอิงของธนาคารกลางยุโรป (ECB) ที่ติดมากับ CurrencyConverter ข้อมูลล่าสุดจึงอาจเก่ากว่าวันที่ใช้งาน แบบจำลองต้องมีข้อมูลอย่างน้อย 2 ค่า และยังไม่ได้ประเมินความแม่นยำ ผลพยากรณ์นี้จัดทำเพื่อการศึกษา

ผู้พัฒนา

Yanisa Weerawattana (https://github.com/tskabb12-star) · สาขาเทคโนโลยีสารสนเทศ สถาบันเทคโนโลยีไทย-ญี่ปุ่น

