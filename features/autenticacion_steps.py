from behave import given, when, then

class SistemaSeguridad:
    def verificar_credenciales(self, email, password):
        if email == "gaston@example.com" and password == "secure123":
            return "Dashboard"
        return "Login"

@given('que el usuario tiene una cuenta registrada con email "{email}"')
def step_given_cuenta_registrada(context, email):
    context.email_registrado = email
    context.sistema = SistemaSeguridad()

@when('ingresa su email "{email}" y su contraseña correcta')
def step_when_ingresa_credenciales(context, email):
    context.resultado_redireccion = context.sistema.verificar_credenciales(email, "secure123")

@then('el sistema debería permitirle el acceso y redirigirlo al panel principal')
def step_then_verificar_acceso(context):
    assert context.resultado_redireccion == "Dashboard"