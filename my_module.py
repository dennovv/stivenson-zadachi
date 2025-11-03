# my_module.py

def greet(name):
  """Приветствует пользователя по имени."""
  return f"Привет, {name}!"

def main():
  """Запускает тест функции greet."""
  print(greet("Алиса"))
  print(greet("Боб"))

if __name__ == "__main__":
  main()

