package repositories

import (
	"context"
	"errors"

	"github.com/jackc/pgx/v5"
	"github.com/jackc/pgx/v5/pgxpool"

	"example.com/gin-course/todo/internal/models"
)

type TodoRepository struct {
	pool *pgxpool.Pool
}

func NewTodoRepository(pool *pgxpool.Pool) *TodoRepository {
	return &TodoRepository{pool: pool}
}

func (r *TodoRepository) Create(ctx context.Context, title string, completed bool) (models.Todo, error) {
	const query = `INSERT INTO todos (title, completed) VALUES ($1, $2) RETURNING id, title, completed`
	var todo models.Todo
	err := r.pool.QueryRow(ctx, query, title, completed).Scan(&todo.ID, &todo.Title, &todo.Completed)
	return todo, err
}

func (r *TodoRepository) List(ctx context.Context) ([]models.Todo, error) {
	const query = `SELECT id, title, completed FROM todos ORDER BY id`
	rows, err := r.pool.Query(ctx, query)
	if err != nil {
		return nil, err
	}
	defer rows.Close()

	todos := make([]models.Todo, 0)
	for rows.Next() {
		var todo models.Todo
		if err := rows.Scan(&todo.ID, &todo.Title, &todo.Completed); err != nil {
			return nil, err
		}
		todos = append(todos, todo)
	}
	return todos, rows.Err()
}

func (r *TodoRepository) Get(ctx context.Context, id int64) (models.Todo, error) {
	const query = `SELECT id, title, completed FROM todos WHERE id = $1`
	var todo models.Todo
	err := r.pool.QueryRow(ctx, query, id).Scan(&todo.ID, &todo.Title, &todo.Completed)
	if errors.Is(err, pgx.ErrNoRows) {
		return models.Todo{}, models.ErrTodoNotFound
	}
	return todo, err
}

func (r *TodoRepository) Update(ctx context.Context, id int64, title string, completed bool) (models.Todo, error) {
	const query = `UPDATE todos SET title = $2, completed = $3 WHERE id = $1 RETURNING id, title, completed`
	var todo models.Todo
	err := r.pool.QueryRow(ctx, query, id, title, completed).Scan(&todo.ID, &todo.Title, &todo.Completed)
	if errors.Is(err, pgx.ErrNoRows) {
		return models.Todo{}, models.ErrTodoNotFound
	}
	return todo, err
}

func (r *TodoRepository) Delete(ctx context.Context, id int64) error {
	const query = `DELETE FROM todos WHERE id = $1`
	result, err := r.pool.Exec(ctx, query, id)
	if err != nil {
		return err
	}
	if result.RowsAffected() == 0 {
		return models.ErrTodoNotFound
	}
	return nil
}
