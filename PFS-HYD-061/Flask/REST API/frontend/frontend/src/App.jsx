
import React, { useEffect, useState } from 'react';
import './App.css';

const API_URL = 'http://localhost:5000/students';

function App() {

    const [students, setStudents] = useState({});
    const [form, setForm] = useState({
        name: '',
        age: '',
        class: ''
    });

    const [editId, setEditId] = useState(null);
    const [message, setMessage] = useState('');

    // GET - Fetch all students
    const getStudents = async () => {
        try {
            const response = await fetch(API_URL);
            const result = await response.json();
            setStudents(result);
        } catch (error) {
            setMessage('Unable to connect to Flask backend');
        }
    };

    useEffect(() => {
        getStudents();
    }, []);

    // Handle input changes
    const handleChange = (e) => {
        setForm({
            ...form,
            [e.target.name]: e.target.value
        });
    };

    // POST / PUT - Save student
    const handleSubmit = async (e) => {
        e.preventDefault();

        const student = {
            name: form.name.trim(),
            age: Number(form.age),
            class: Number(form.class)
        };

        if (!student.name || !student.age || !student.class) {
            setMessage('Please enter all details');
            return;
        }

        try {
            const url = editId
                ? `${API_URL}/${editId}`
                : API_URL;

            const method = editId ? 'PUT' : 'POST';

            const response = await fetch(url, {
                method: method,
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(student)
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.msg || 'Operation failed');
            }

            setMessage(result.msg);
            setForm({ name: '', age: '', class: '' });
            setEditId(null);

            getStudents();

        } catch (error) {
            setMessage(error.message);
        }
    };

    // Load student details into form
    const handleEdit = (id) => {
        const student = students[id];

        setForm({
            name: student.name,
            age: student.age,
            class: student.class
        });

        setEditId(id);
    };

    // DELETE - Remove student
    const handleDelete = async (id) => {
        if (!window.confirm('Are you sure you want to delete?')) {
            return;
        }

        try {
            const response = await fetch(`${API_URL}/${id}`, {
                method: 'DELETE'
            });

            const result = await response.json();

            if (!response.ok) {
                throw new Error(result.msg);
            }

            setMessage(result.msg);
            getStudents();

        } catch (error) {
            setMessage(error.message);
        }
    };

    // Cancel editing
    const cancelEdit = () => {
        setEditId(null);
        setForm({ name: '', age: '', class: '' });
    };

    return (
        <div className="container">

            <h1>Student Management System</h1>

            <p className="subtitle">
                React + Flask REST API + CORS
            </p>

            {message && (
                <div className="message">
                    {message}
                </div>
            )}

            <div className="form-box">

                <h2>
                    {editId ? 'Update Student' : 'Register Student'}
                </h2>

                <form onSubmit={handleSubmit}>

                    <input
                        type="text"
                        name="name"
                        placeholder="Enter student name"
                        value={form.name}
                        onChange={handleChange}
                        required
                    />

                    <input
                        type="number"
                        name="age"
                        placeholder="Enter age"
                        value={form.age}
                        onChange={handleChange}
                        min="1"
                        required
                    />

                    <input
                        type="number"
                        name="class"
                        placeholder="Enter class"
                        value={form.class}
                        onChange={handleChange}
                        min="1"
                        required
                    />

                    <button type="submit">
                        {editId ? 'Update Student' : 'Add Student'}
                    </button>

                    {editId && (
                        <button
                            type="button"
                            className="cancel"
                            onClick={cancelEdit}
                        >
                            Cancel
                        </button>
                    )}

                </form>

            </div>

            <div className="table-box">

                <div className="table-heading">
                    <h2>Student Details</h2>

                    <button onClick={getStudents}>
                        Refresh
                    </button>
                </div>

                <table>

                    <thead>
                        <tr>
                            <th>ID</th>
                            <th>Name</th>
                            <th>Age</th>
                            <th>Class</th>
                            <th>Actions</th>
                        </tr>
                    </thead>

                    <tbody>

                        {Object.entries(students).map(([id, student]) => (

                            <tr key={id}>
                                <td>{id}</td>
                                <td>{student.name}</td>
                                <td>{student.age}</td>
                                <td>{student.class}</td>

                                <td>
                                    <button
                                        className="edit"
                                        onClick={() => handleEdit(id)}
                                    >
                                        Edit
                                    </button>

                                    <button
                                        className="delete"
                                        onClick={() => handleDelete(id)}
                                    >
                                        Delete
                                    </button>
                                </td>
                            </tr>

                        ))}

                    </tbody>

                </table>

                {Object.keys(students).length === 0 && (
                    <p>No students found</p>
                )}

            </div>

        </div>
    );
}

export default App;
