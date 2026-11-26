from datetime import datetime

from blog.comment import Comment
from blog.person.name import Name
from blog.person.person import Person
from blog.post import Post

post = Post(
    author=Person(
        name=Name(first_name="Иван", last_name="Иванов"),
        registered_on=datetime.now(),
    ),
    text="некоторый текст",
)

comment = Comment(
    author=Person(
        name=Name(first_name="Мария", last_name="Петрова"),
        registered_on=datetime.now(),
    ),
    post=post,
    text="Отличный пост!",
)

print(post)
print(comment)
