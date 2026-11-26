class User:
    def __init__(self, user_id: int, name: str, email: str):
        self._id = user_id
        self._name = name
        self.email = email

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str):
        if "@" not in value:
            raise ValueError("Email must contain '@'")
        self._email = value

    def __str__(self) -> str:
        return f"{self._name} ({self._email})"


class Admin(User):
    def __init__(self, user_id: int, name: str, email: str, role: str = "admin"):
        super().__init__(user_id, name, email)
        self._role = role

    def delete_review(self, review) -> None:
        print(f"Администратор {self._name} удалил отзыв")
