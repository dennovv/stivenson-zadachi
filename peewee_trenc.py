from peewee import SqliteDatabase, Model, CharField, IntegerField

# подключаемся к базе данных my_database.db
db = SqliteDatabase("my_database.db")


# создаём модель User
class User(Model):
    # имя пользователя, CharField -- строка
    name = CharField()
    # возраст пользователя, IntegerField -- целое число
    age = IntegerField()

    # во внутреннем классе Meta указываем нашу базу данных
    class Meta:
        database = db

user1 = User(name="Дима", age=25)
user1.save()
user2 = User(name="Костя", age=30)
user2.save()

users = User.select() # получаем список пользователей
for user in users:
    print(user.name, user.age)

# путь к базе данных
DB_PATH = "database.db"
# этот токен нужно получить при создании бота у @BotFather
BOT_TOKEN = "8224230944:AAHqVt-k87pE5kEs5QHIZvZ2YFpYlpaA2Ik"

# поддерживаемые команды
DEFAULT_COMMANDS = (
    ("newtask", "Создать задачу"),
    ("tasks", "Последние 10 задач"),
    ("today", "Задачи на сегодня"),
)

# формат назначенной даты у задачи
DATE_FORMAT = "%d.%m.%Y"

class BaseModel(Model):
    class Meta:
        database = db

class User(BaseModel):
    user_id = IntegerField(primary_key=True)
    username = CharField()
    first_name = CharField()
    last_name = CharField(null=True)

class Task(BaseModel):
    task_id = AutoField()
    user = ForeignKeyField(User, backref="tasks")
    title = CharField()
    due_date = DateField()
    is_done = BooleanField(default=False)

    def __str__(self):
        return "{task_id}. {check} {title} - {due_date}".format(
            task_id=self.task_id,
            check="[V]" if self.is_done else "[ ]",
            title=self.title,
            due_date=self.due_date.strftime(DATE_FORMAT),
        )


