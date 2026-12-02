package routes

import (
	"net/http"

	"github.com/gin-gonic/gin"

	"example.com/gin-course/todo/internal/handlers"
)

func New(handler *handlers.TodoHandler) *gin.Engine {
	router := gin.New()
	router.Use(gin.Logger())
	router.Use(gin.Recovery())

	router.GET("/health", func(c *gin.Context) {
		c.JSON(http.StatusOK, gin.H{"status": "ok"})
	})

	todos := router.Group("/todos")
	todos.POST("", handler.Create)
	todos.GET("", handler.List)
	todos.GET("/:id", handler.Get)
	todos.PUT("/:id", handler.Update)
	todos.DELETE("/:id", handler.Delete)
	return router
}
