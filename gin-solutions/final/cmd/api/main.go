package main

import (
	"context"
	"log"

	"example.com/gin-course/todo/internal/config"
	"example.com/gin-course/todo/internal/database"
	"example.com/gin-course/todo/internal/handlers"
	"example.com/gin-course/todo/internal/repositories"
	"example.com/gin-course/todo/internal/routes"
	"example.com/gin-course/todo/internal/services"
)

func main() {
	if err := run(); err != nil {
		log.Fatal(err)
	}
}

func run() error {
	cfg, err := config.Load()
	if err != nil {
		return err
	}

	pool, err := database.Open(context.Background(), cfg.DatabaseURL)
	if err != nil {
		return err
	}
	defer pool.Close()

	repository := repositories.NewTodoRepository(pool)
	service := services.NewTodoService(repository)
	handler := handlers.NewTodoHandler(service)
	router := routes.New(handler)
	return router.Run("127.0.0.1:" + cfg.Port)
}
