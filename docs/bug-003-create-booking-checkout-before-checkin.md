# BUG-003: POST /booking принимает дату выезда раньше даты заезда

- **Окружение:** Restful-Booker API, https://restful-booker.herokuapp.com, проверено 29.11.2026
- **Серьёзность:** Major
- **Шаги воспроизведения:**
  1. Отправить `POST /booking` с заголовком `Content-Type: application/json` и телом:
     ```json
     {
       "firstname": "Ivan",
       "lastname": "Tester",
       "totalprice": 150,
       "depositpaid": true,
       "bookingdates": {"checkin": "2026-12-10", "checkout": "2026-12-05"},
       "additionalneeds": "Breakfast"
     }
     ```
  2. Посмотреть код и тело ответа
- **Ожидаемый результат:** код 400 Bad Request и сообщение, что дата выезда не может быть раньше даты заезда
- **Фактический результат:** код 200 OK, бронь создана (`bookingid` 3138) с `checkin` 2026-12-10 и `checkout` 2026-12-05
- **Влияние:** в системе сохраняются некорректные брони, это может ломать расчёт стоимости и занятость номеров
- **Приложения:** Postman, запрос `POST /booking` с некорректными датами, ответ 200
