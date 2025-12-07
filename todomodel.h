#ifndef TODOMODEL_H
#define TODOMODEL_H

#include <QObject>
#include <QStringList>
#include <QStringListModel>

class TodoModel : public QObject
{
    Q_OBJECT
    Q_PROPERTY(QStringList todos READ todos WRITE setTodos NOTIFY todosChanged)

public:
    explicit TodoModel(QObject *parent = nullptr);

    QStringList todos() const;
    void setTodos(const QStringList &todos);

    Q_INVOKABLE void addTodo(const QString &todo);
    Q_INVOKABLE void removeTodo(int index);

signals:
    void todosChanged();

private:
    QStringList m_todos;
};

#endif // TODOMODEL_H
