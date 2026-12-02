package services

import (
	"context"
	"errors"
	"testing"

	"example.com/gin-course/todo/internal/models"
)

type updateRepository struct {
	TodoRepository
	called bool
}

func (r *updateRepository) Update(_ context.Context, id int64, title string, completed bool) (models.Todo, error) {
	r.called = true
	return models.Todo{ID: id, Title: title, Completed: completed}, nil
}

func TestUpdateValidatesTitleAndAcceptsFalse(t *testing.T) {
	repo := &updateRepository{}
	service := NewTodoService(repo)

	if _, err := service.Update(t.Context(), 1, " \t ", false); !errors.Is(err, ErrInvalidTitle) || repo.called {
		t.Fatalf("invalid title: err = %v, repository called = %v", err, repo.called)
	}

	got, err := service.Update(t.Context(), 1, " Walk ", false)
	want := models.Todo{ID: 1, Title: "Walk", Completed: false}
	if err != nil || !repo.called || got != want {
		t.Fatalf("Update = %+v, err = %v, repository called = %v", got, err, repo.called)
	}
}
