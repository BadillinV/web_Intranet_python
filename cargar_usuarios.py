import functions.load_django
import pandas as pd

from company.models import User, Company

path_file = 'C:\\Users\\soporte06\\Desktop\\Proyectos Web Django\\intranet\\Usuarios.xlsx'

df = pd.read_excel(path_file)

for index, row in df.iterrows():
    username = row['username']
    password = row['password']
    first_name = row['nombre']
    last_name = row['apellido']
    email = row['email']
    company = Company.objects.get(pk=row['id_empresa'])

    user: User = User.objects.create_user(username=username, email=email, password=password, first_name=first_name,
                                          last_name=last_name, company=company)
    user.groups.add(row['id_grupo'])

    print(f'{index + 1} OK')
