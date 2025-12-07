#include "todomodel.h"

TodoModel::TodoModel(QObject *parent)
    : QObject{parent}
{
    // Initialize with some default todos
    m_todos << "Buy groceries" << "Finish project report" << "Call dentist";
}

QStringList TodoModel::todos() const
{
    return m_todos;
}

void TodoModel::setTodos(const QStringList &todos)
{
    if (m_todos != todos) {
        m_todos = todos;
        emit todosChanged();
    }
}

void TodoModel::addTodo(const QString &todo)
{
    if (!todo.trimmed().isEmpty()) {
        m_todos.append(todo.trimmed());
        emit todosChanged();
    }
}

void TodoModel::removeTodo(int index)
{
    if (index >= 0 && index < m_todos.size()) {
        m_todos.removeAt(index);
        emit todosChanged();
    }
}
