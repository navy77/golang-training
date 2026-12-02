package models

import "errors"

type Todo struct {
	ID        int64  `json:"id"`
	Title     string `json:"title"`
	Completed bool   `json:"completed"`
}

// ErrTodoNotFound is returned when there is no Todo for the supplied ID.
var ErrTodoNotFound = errors.New("todo not found")
