package services

import (
	"context"
	"errors"
	"strings"

	"example.com/gin-course/todo/internal/models"
)

var ErrInvalidTitle = errors.New("title must contain text")

type TodoRepository interface {
	Create(ctx context.Context, title string, completed bool) (models.Todo, error)
	List(ctx context.Context) ([]models.Todo, error)
	Get(ctx context.Context, id int64) (models.Todo, error)
	Update(ctx context.Context, id int64, title string, completed bool) (models.Todo, error)
	Delete(ctx context.Context, id int64) error
}

type TodoService struct {
	repository TodoRepository
}

func NewTodoService(repository TodoRepository) *TodoService {
	return &TodoService{repository: repository}
}

func (s *TodoService) Create(ctx context.Context, title string, completed bool) (models.Todo, error) {
	title = strings.TrimSpace(title)
	if title == "" {
		return models.Todo{}, ErrInvalidTitle
	}
	return s.repository.Create(ctx, title, completed)
}

func (s *TodoService) List(ctx context.Context) ([]models.Todo, error) {
	return s.repository.List(ctx)
}

func (s *TodoService) Get(ctx context.Context, id int64) (models.Todo, error) {
	return s.repository.Get(ctx, id)
}

func (s *TodoService) Update(ctx context.Context, id int64, title string, completed bool) (models.Todo, error) {
	title = strings.TrimSpace(title)
	if title == "" {
		return models.Todo{}, ErrInvalidTitle
	}
	return s.repository.Update(ctx, id, title, completed)
}

func (s *TodoService) Delete(ctx context.Context, id int64) error {
	return s.repository.Delete(ctx, id)
}
