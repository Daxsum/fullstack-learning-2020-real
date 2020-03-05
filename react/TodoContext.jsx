import React, { createContext, useContext, useReducer } from 'react';

const TodoContext = createContext();

const todoReducer = (state, action) => {
    switch (action.type) {
        case 'ADD_TODO':
            return [...state, {
                id: Date.now(),
                text: action.payload,
                completed: false
            }];
        case 'TOGGLE_TODO':
            return state.map(todo =>
                todo.id === action.payload
                    ? { ...todo, completed: !todo.completed }
                    : todo
            );
        case 'DELETE_TODO':
            return state.filter(todo => todo.id !== action.payload);
        default:
            return state;
    }
};

export function TodoProvider({ children }) {
    const [todos, dispatch] = useReducer(todoReducer, []);

    return (
        <TodoContext.Provider value={{ todos, dispatch }}>
            {children}
        </TodoContext.Provider>
    );
}

export function useTodos() {
    const context = useContext(TodoContext);
    if (!context) {
        throw new Error('useTodos must be used within TodoProvider');
    }
    return context;
}

function TodoList() {
    const { todos, dispatch } = useTodos();

    return (
        <ul>
            {todos.map(todo => (
                <li key={todo.id}>
                    <input
                        type="checkbox"
                        checked={todo.completed}
                        onChange={() => dispatch({ type: 'TOGGLE_TODO', payload: todo.id })}
                    />
                    <span style={{ textDecoration: todo.completed ? 'line-through' : 'none' }}>
                        {todo.text}
                    </span>
                    <button onClick={() => dispatch({ type: 'DELETE_TODO', payload: todo.id })}>
                        Delete
                    </button>
                </li>
            ))}
        </ul>
    );
}

function AddTodo() {
    const [text, setText] = React.useState('');
    const { dispatch } = useTodos();

    const handleSubmit = (e) => {
        e.preventDefault();
        if (text.trim()) {
            dispatch({ type: 'ADD_TODO', payload: text });
            setText('');
        }
    };

    return (
        <form onSubmit={handleSubmit}>
            <input
                value={text}
                onChange={(e) => setText(e.target.value)}
                placeholder="Add todo..."
            />
            <button type="submit">Add</button>
        </form>
    );
}

function App() {
    return (
        <TodoProvider>
            <h1>Todo App</h1>
            <AddTodo />
            <TodoList />
        </TodoProvider>
    );
}

export default App;
