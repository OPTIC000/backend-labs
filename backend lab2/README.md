# Лабораторная работа №2

## HTTP-методы: обработка GET, POST, PUT, DELETE

**Выполнил:** Яндовицкий Никита Александрович 
**Группа:** ПИЖ-б-о-25-1 
**Вариант:** 1 
**Преподаватель:** Орлова А. Ю.

---

## Цель работы: 
Освоить обработку различных HTTP-методов (GET, POST, PUT, DELETE) в Express/Flask. 
Научиться реализовывать CRUD операции над коллекцией объектов, хранящейся в памяти сервера, а также возвращать корректные HTTP-коды ответов (200, 201, 404).

---

## Теоретическое обоснование
### CRUD

**CRUD** — четыре базовые операции над данными:

- **C**reate — создание;
- **R**ead — чтение;
- **U**pdate — обновление;
- **D**elete — удаление.

### Соответствие CRUD и HTTP-методов

| CRUD | HTTP-метод | Пример URL |
|---|---|---|
| Create | `POST` | `/users` |
| Read | `GET` | `/users`, `/users/:id` |
| Update | `PUT` / `PATCH` | `/users/:id` |
| Delete | `DELETE` | `/users/:id` |

**`PUT`** заменяет ресурс целиком, **`PATCH`** обновляет отдельные поля.

### Коды состояния (HTTP Status Codes)

| Код | Название | Когда используется |
|---|---|---|
| 200 | OK | Успешный запрос |
| 201 | Created | Ресурс успешно создан (`POST`) |
| 204 | No Content | Успешно, но тело ответа отсутствует (`DELETE`, `PUT`) |
| 400 | Bad Request | Некорректный запрос / невалидные данные |
| 401 | Unauthorized | Требуется аутентификация |
| 403 | Forbidden | Доступ запрещён |
| 404 | Not Found | Ресурс не найден |
| 409 | Conflict | Конфликт (например, дубликат) |
| 422 | Unprocessable Entity | Данные корректны синтаксически, но не прошли валидацию |
| 500 | Internal Server Error | Внутренняя ошибка сервера |

---

## Выполнение индивидуального задания
### GET - Все задачи http://localhost:3000/items
<img width="1423" height="65" alt="image" src="https://github.com/user-attachments/assets/302b20d6-9756-4078-8b64-f4979931ab08" />

### GET - 1 задача http://localhost:3000/items/1
<img width="429" height="50" alt="image" src="https://github.com/user-attachments/assets/d56c4896-393f-4dd4-b449-8e34dc51822a" />

### GET - проверка 404 http://localhost:3000/items/999
<img width="282" height="50" alt="image" src="https://github.com/user-attachments/assets/e59c2f85-8cd3-4d2d-9f39-8d3d8313eb63" />

### POST - создание 
<img width="1426" height="71" alt="image" src="https://github.com/user-attachments/assets/2dee8c44-96be-4c9c-8b1c-204982a67e3d" />

### PUT - обновить задачу 
<img width="418" height="69" alt="image" src="https://github.com/user-attachments/assets/d0a60599-407b-43de-8540-7a88a185ccb4" />

### DELETE - удалить задачу
<img width="1532" height="80" alt="image" src="https://github.com/user-attachments/assets/b82cea1f-8bd1-4da8-bd06-905df1de7813" />

---

## Контрольные вопросы

1. **Что такое CRUD? Расшифруйте каждую букву.**  
   CRUD — четыре базовые операции над данными: **C**reate (создание), **R**ead (чтение), **U**pdate (обновление), **D**elete (удаление).

2. **Какие HTTP-методы соответствуют операциям CRUD?**  
   Create — `POST`; Read — `GET`; Update — `PUT` / `PATCH`; Delete — `DELETE`.

3. **Что такое идемпотентность HTTP-методов? Какие методы идемпотентны?**  
   Идемпотентность — свойство операции давать одинаковый результат при многократном повторении. Идемпотентны `GET`, `PUT`, `DELETE`, `HEAD`, `OPTIONS`. Неидемпотентны `POST`, `PATCH` (в общем случае).

4. **Какой код ответа возвращается при успешном создании ресурса (POST)?**  
   201 Created.

5. **Какой код ответа возвращается при успешном удалении ресурса?**  
   200 OK (с телом) или 204 No Content (без тела).

6. **Что такое middleware в Express? Для чего используется `express.json()`?**  
   Middleware — функция `(req, res, next)`, выполняющаяся между получением запроса и обработчиком (логирование, аутентификация, парсинг тела). `express.json()` парсит тело запроса с `Content-Type: application/json` и помещает результат в `req.body`.

7. **Как получить параметры из тела POST-запроса в Express?**  
   Подключить `app.use(express.json())`, затем читать `req.body`:
   ```js
   app.post('/users', (req, res) => {
     const { name } = req.body;
   });
   ```

8. **Как получить параметр из URL (например, ID)?**  
   Объявить в маршруте `/users/:id` и читать `req.params.id`.

9. **Как найти элемент в массиве по ID?**  
   ```js
   const user = users.find(u => u.id === Number(req.params.id));
   ```

10. **Какой код ответа возвращается, если ресурс не найден?**  
    404 Not Found.

11. **Как отправить JSON-ответ в Express?**  
    ```js
    res.json({ id: 1, name: 'Иван' });
    ```

12. **Как вернуть статус-код 201 в Express?**  
    ```js
    res.status(201).json({ id: newUser.id });
    ```

13. **Что произойдёт с данными в памяти при перезапуске сервера?**  
    Данные, хранящиеся в переменных/массивах в памяти процесса, будут потеряны. Для сохранения нужно использовать файл или БД (например, SQLite).

14. **Как добавить новый элемент в массив?**  
    ```js
    users.push({ id: nextId++, name: 'Иван' });
    ```

15. **Как удалить элемент из массива?**  
    ```js
    const index = users.findIndex(u => u.id === id);
    if (index !== -1) users.splice(index, 1);
    ```


