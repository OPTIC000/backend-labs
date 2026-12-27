const express = require('express');
const app = express();
const port = 3000;

app.use(express.json());

// Middleware для логирования
app.use((req, res, next) => {
    console.log(`[${new Date().toISOString()}] ${req.method} ${req.url}`);
    next();
});

let tasks = [
    { id: 1, title: 'Изучить Express', done: true },
    { id: 2, title: 'Сделать лабораторную работу №2', done: false },
    { id: 3, title: 'Подготовить отчёт', done: false }
];

let nextId = 4;

app.get('/items', (req, res) => {
    res.json({
        count: tasks.length,
        items: tasks
    });
});

app.get('/items/:id', (req, res) => {
    const id = parseInt(req.params.id);
    const task = tasks.find(t => t.id === id);

    if (!task) {
        return res.status(404).json({ error: 'Задача не найдена' });
    }

    res.json(task);
});

app.post('/items', (req, res) => {
    const { title, done } = req.body;

    if (!title || typeof title !== 'string' || title.trim() === '') {
        return res.status(400).json({
            error: 'Поле title обязательно и должно быть непустой строкой'
        });
    }

    if (done !== undefined && typeof done !== 'boolean') {
        return res.status(400).json({
            error: 'Поле done должно быть логическим значением (true/false)'
        });
    }

    const newTask = {
        id: nextId++,
        title: title.trim(),
        done: done !== undefined ? done : false
    };

    tasks.push(newTask);

    res.status(201).json(newTask);
});

app.put('/items/:id', (req, res) => {
    const id = parseInt(req.params.id);
    const index = tasks.findIndex(t => t.id === id);

    if (index === -1) {
        return res.status(404).json({ error: 'Задача не найдена' });
    }

    const { title, done } = req.body;

    if (title !== undefined && (typeof title !== 'string' || title.trim() === '')) {
        return res.status(400).json({
            error: 'Поле title должно быть непустой строкой'
        });
    }

    if (done !== undefined && typeof done !== 'boolean') {
        return res.status(400).json({
            error: 'Поле done должно быть логическим значением (true/false)'
        });
    }

    tasks[index] = {
        id: id,
        title: title !== undefined ? title.trim() : tasks[index].title,
        done: done !== undefined ? done : tasks[index].done
    };

    res.json(tasks[index]);
});

app.delete('/items/:id', (req, res) => {
    const id = parseInt(req.params.id);
    const index = tasks.findIndex(t => t.id === id);

    if (index === -1) {
        return res.status(404).json({ error: 'Задача не найдена' });
    }

    const deletedTask = tasks.splice(index, 1)[0];

    res.json({
        message: 'Задача удалена',
        deleted: deletedTask
    });
});

app.use((req, res) => {
    res.status(404).json({ error: 'Маршрут не найден' });
});

app.listen(port, () => {
    console.log(`Сервер запущен на http://localhost:${port}`);
});