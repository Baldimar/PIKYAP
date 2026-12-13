from behave import given, when, then
from rectangle import Rectangle


@given('прямоугольник {w:d} на {h:d}')
def create(context, w, h):
    context.rect = Rectangle(w, h)


@when('вычислена площадь')
def calculate(context):
    context.value = context.rect.square()


@then('результат равен {s:d}')
def check(context, s):
    assert context.value == s
