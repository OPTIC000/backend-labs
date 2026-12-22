const express = require('express');
const app = express();
const port = 3000;

app.get('/', (req, res) => {
res.send('Добро пожаловать на базовый сервер!');
});

app.get('/api/users', (req, res) => {
  const users = [
    { id: 1, name: 'Владислав', email: 'vlad123@example.com' },
    { id: 2, name: 'Евгений', email: 'jenya000@example.com' },
    { id: 3, name: 'Андрей', email: 'andrey88@example.com' }
  ];
  res.json(users);
});

app.get('/api/roles', (req, res) => {
  const roles = [
    { id: 1, name: 'admin', description: 'Администратор' },
    { id: 2, name: 'user', description: 'Обычный пользователь' },
    { id: 3, name: 'guest', description: 'Гость' }
  ];
  res.json(roles);
});

app.use((req, res) => {
res.status(404).json({ error: 'Not Found' });
});

app.listen(port, () => {
console.log(`Сервер запущен на http://localhost:${port}`);
});