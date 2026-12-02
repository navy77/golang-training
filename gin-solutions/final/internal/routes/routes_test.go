package routes

import (
	"context"
	"errors"
	"net/http"
	"net/http/httptest"
	"strings"
	"testing"

	"github.com/gin-gonic/gin"

	"example.com/gin-course/todo/internal/handlers"
	"example.com/gin-course/todo/internal/models"
	"example.com/gin-course/todo/internal/services"
)

type fakeRepository struct {
	services.TodoRepository
}

func (fakeRepository) Get(_ context.Context, id int64) (models.Todo, error) {
	switch id {
	case 1:
		return models.Todo{ID: 1, Title: "Walk"}, nil
	case 2:
		return models.Todo{}, models.ErrTodoNotFound
	default:
		return models.Todo{}, errors.New("database unavailable")
	}
}

func (fakeRepository) Update(_ context.Context, id int64, title string, completed bool) (models.Todo, error) {
	return models.Todo{ID: id, Title: title, Completed: completed}, nil
}

func TestTodoHTTPResponses(t *testing.T) {
	gin.SetMode(gin.TestMode)
	router := New(handlers.NewTodoHandler(services.NewTodoService(fakeRepository{})))
	cases := []struct {
		name, method, path, input, body string
		status                          int
	}{
		{"invalid-id", "GET", "/todos/abc", "", `{"error":"id must be a positive integer"}`, 400},
		{"found", "GET", "/todos/1", "", `{"id":1,"title":"Walk","completed":false}`, 200},
		{"missing", "GET", "/todos/2", "", `{"error":"todo not found"}`, 404},
		{"database-error", "GET", "/todos/3", "", `{"error":"database operation failed"}`, 500},
		{"missing-completed", "PUT", "/todos/1", `{"title":"Walk"}`, `{"error":"completed is required"}`, 400},
		{"update-false", "PUT", "/todos/1", `{"title":"Walk","completed":false}`, `{"id":1,"title":"Walk","completed":false}`, 200},
	}

	for _, tc := range cases {
		t.Run(tc.name, func(t *testing.T) {
			req := httptest.NewRequest(tc.method, tc.path, strings.NewReader(tc.input))
			req.Header.Set("Content-Type", "application/json")
			result := httptest.NewRecorder()
			router.ServeHTTP(result, req)
			if result.Code != tc.status || result.Body.String() != tc.body {
				t.Fatalf("response = %d %s, want %d %s", result.Code, result.Body.String(), tc.status, tc.body)
			}
		})
	}
}

func TestHealthRoute(t *testing.T) {
	gin.SetMode(gin.TestMode)
	router := New(handlers.NewTodoHandler(services.NewTodoService(fakeRepository{})))
	result := httptest.NewRecorder()
	router.ServeHTTP(result, httptest.NewRequest(http.MethodGet, "/health", nil))
	if result.Code != http.StatusOK || result.Body.String() != `{"status":"ok"}` {
		t.Fatalf("health = %d %s", result.Code, result.Body.String())
	}
}
