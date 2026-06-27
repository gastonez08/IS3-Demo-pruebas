Feature: Autenticación de Usuarios al Sistema

  Scenario: Inicio de sesión exitoso con credenciales válidas
    Given que el usuario tiene una cuenta registrada con email "gaston@example.com"
    When ingresa su email "gaston@example.com" y su contraseña correcta
    Then el sistema debería permitirle el acceso y redirigirlo al panel principal