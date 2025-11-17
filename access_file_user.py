import pandas as pd
from pathlib import Path

BASE_PATH = Path(__file__).parent.resolve()
DIR_PATH = BASE_PATH / 'users.json'

try:
    df = pd.read_json(DIR_PATH, encoding='utf-8')
except:
    df = pd.DataFrame(columns=["id", "user", "password"])


def insert_user(user, password):
    global df

    if find_by_user(user).empty:
        df_new = pd.DataFrame({
            "id": df['id'].max() + 1 if not df.empty else 1,
            "user": [user],
            "password": [password]
        })

        df = pd.concat([df, df_new], ignore_index=True)
        df.to_json(DIR_PATH, force_ascii=False, indent=4, orient='records')
        return "Usuário cadastrado com sucesso!"

    return "Usuário já existe!"


def update_user(user, new_password):
    global df

    df.loc[df['user'] == user, 'password'] = new_password
    df.to_json(DIR_PATH, force_ascii=False, indent=4, orient='records')
    return "Senha atualizada!"


def delete_user(user):
    global df

    df.loc[df['user'] == user, :] = None
    df.dropna(inplace=True)
    df.to_json(DIR_PATH, force_ascii=False, indent=4, orient='records')
    return "Usuário excluído!"


def find_by_user(user: str):
    return df[df['user'] == user]
