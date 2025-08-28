const express = require('express');
const cors = require('cors');
const bodyParser = require('body-parser');

const app = express();
const PORT = process.env.PORT || 3000;
const HOST = process.env.HOST || '0.0.0.0';

// Middleware
app.use(cors()); // Cho phép truy cập từ các domain khác
app.use(bodyParser.json()); // Parse JSON data
app.use(bodyParser.urlencoded({ extended: true }));

// In-memory database (thay thế cho database thật)
let users = [
    { id: 1, name: 'Nguyễn Văn A', email: 'nguyenvana@example.com', age: 25 },
    { id: 2, name: 'Trần Thị B', email: 'tranthib@example.com', age: 30 },
    { id: 3, name: 'Lê Văn C', email: 'levanc@example.com', age: 28 }
];

// Routes

// GET / - Trang chủ
app.get('/', (req, res) => {
    res.json({
        message: 'Chào mừng đến với Simple API!',
        endpoints: {
            'GET /api/users': 'Lấy danh sách tất cả users',
            'GET /api/users/:id': 'Lấy thông tin user theo ID',
            'POST /api/users': 'Tạo user mới',
            'PUT /api/users/:id': 'Cập nhật user',
            'DELETE /api/users/:id': 'Xóa user'
        }
    });
});

// GET /api/users - Lấy danh sách tất cả users
app.get('/api/users', (req, res) => {
    res.json({
        success: true,
        data: users,
        count: users.length
    });
});

// GET /api/users/:id - Lấy thông tin user theo ID
app.get('/api/users/:id', (req, res) => {
    const id = parseInt(req.params.id);
    const user = users.find(u => u.id === id);
    
    if (!user) {
        return res.status(404).json({
            success: false,
            message: 'Không tìm thấy user với ID này'
        });
    }
    
    res.json({
        success: true,
        data: user
    });
});

// POST /api/users - Tạo user mới
app.post('/api/users', (req, res) => {
    const { name, email, age } = req.body;
    
    // Validation
    if (!name || !email || !age) {
        return res.status(400).json({
            success: false,
            message: 'Vui lòng cung cấp đầy đủ thông tin: name, email, age'
        });
    }
    
    // Kiểm tra email đã tồn tại chưa
    const existingUser = users.find(u => u.email === email);
    if (existingUser) {
        return res.status(400).json({
            success: false,
            message: 'Email đã tồn tại'
        });
    }
    
    // Tạo user mới
    const newUser = {
        id: users.length > 0 ? Math.max(...users.map(u => u.id)) + 1 : 1,
        name,
        email,
        age: parseInt(age)
    };
    
    users.push(newUser);
    
    res.status(201).json({
        success: true,
        message: 'Tạo user thành công',
        data: newUser
    });
});

// PUT /api/users/:id - Cập nhật user
app.put('/api/users/:id', (req, res) => {
    const id = parseInt(req.params.id);
    const { name, email, age } = req.body;
    
    const userIndex = users.findIndex(u => u.id === id);
    
    if (userIndex === -1) {
        return res.status(404).json({
            success: false,
            message: 'Không tìm thấy user với ID này'
        });
    }
    
    // Cập nhật thông tin
    if (name) users[userIndex].name = name;
    if (email) users[userIndex].email = email;
    if (age) users[userIndex].age = parseInt(age);
    
    res.json({
        success: true,
        message: 'Cập nhật user thành công',
        data: users[userIndex]
    });
});

// DELETE /api/users/:id - Xóa user
app.delete('/api/users/:id', (req, res) => {
    const id = parseInt(req.params.id);
    const userIndex = users.findIndex(u => u.id === id);
    
    if (userIndex === -1) {
        return res.status(404).json({
            success: false,
            message: 'Không tìm thấy user với ID này'
        });
    }
    
    const deletedUser = users.splice(userIndex, 1)[0];
    
    res.json({
        success: true,
        message: 'Xóa user thành công',
        data: deletedUser
    });
});

// Error handling middleware
app.use((err, req, res, next) => {
    console.error(err.stack);
    res.status(500).json({
        success: false,
        message: 'Có lỗi xảy ra trong server'
    });
});

// 404 handler - phải đặt ở cuối cùng
app.use('*', (req, res) => {
    console.log(`404 - Endpoint không tồn tại: ${req.method} ${req.originalUrl}`);
    res.status(404).json({
        success: false,
        message: 'Endpoint không tồn tại',
        path: req.originalUrl,
        method: req.method
    });
});

// Khởi động server
app.listen(PORT, HOST, () => {
    console.log(`🚀 Server đang chạy tại http://${HOST}:${PORT}`);
    console.log(`📖 API Documentation: http://${HOST}:${PORT}`);
    console.log(`🌍 Environment: ${process.env.NODE_ENV || 'development'}`);
});
