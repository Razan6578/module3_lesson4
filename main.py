import django
import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "blog.settings")
django.setup()

from accounts.models import Role, User
from tasks.models import Task


#--- Створення ролей ---
#Role.objects.create(name = 'admin')
#Role.objects.create(name = 'moderator')
#Role.objects.create(name = 'simple_user')

#--- Створюємо юзерів ---
#admin = Role.objects.get(id = 1)
#moderator = Role.objects.get(id = 2)

#User.objects.create(name = "Віталій", email = "vitaliy@gmail.com", role = admin)
#User.objects.create(name = "Олена", email = "olena@gmail.com", role = moderator)

# user1 = User.objects.get(name = 'Віталій')
# user1.name = "Олег"
# user1.save()

# --- Створюємо задачі ---
user1 = User.objects.get(id = 1)
user2 = User.objects.get(id = 2)

# Task.objects.create(
#     title = "Задача 1",
#     description = "Якийсь опис першої задачі",
#     status = "in progress",
#     owner = user1
# )

# Task.objects.create(
#     title = "Задача 2",
#     description = "Якийсь опис другої задачі",
#     status = "done",
#     owner = user2
# )

comlete_tasks = Task.objects.filter(status = "done")
for task in list(comlete_tasks):
    print(task)
