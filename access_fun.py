from access_file_user import find_by_user, update_user, delete_user, insert_user

def login(user: str, password: str) -> bool:
    df = find_by_user(user)
    if df.empty:
        return False
    return df.iloc[0]["password"] == password


def resetPassword(user: str, password: str, new_password: str) -> str:
    if not login(user, password):
        return "Credenciais inválidas!"
    update_user(user, new_password)
    return "Senha alterada com sucesso!"


def updateUser(user: str, password: str, new_user: str) -> str:
    if not login(user, password):
        return "Credenciais inválidas!"

    df = find_by_user(user)
    senha = df.iloc[0]["password"]

    delete_user(user)
    insert_user(new_user, senha)

    return "Usuário alterado com sucesso!"
