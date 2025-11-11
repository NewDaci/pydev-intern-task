import requests

url = 'https://jsonplaceholder.typicode.com/users'

try:
    res = requests.get(url)
    res.raise_for_status()
    data = res.json()

    if not data:
        print("No users found.")
        exit()
        
    print('Total users:', len(data))
    print('------------------------')


    for user in data:
        print('User', user['id'], ':')
        print('     ', 'Name:', user['name'])
        print('     ', 'Username:', user['username'])
        print('     ', 'Email:', user['email'])
        print('     ', 'City:', user['address']['city'])
        print('---')


    print('------------------------------------------')
    # Users whose city name starts with the letter 'S'
    print("Users from cities starting with 'S':")
    for user in data:
        if user['address']['city'].startswith('S'):
            print('User', user['id'], ':')
            print('     ', 'Name:', user['name'])
            print('     ', 'Username:', user['username'])
            print('     ', 'Email:', user['email'])
            print('     ', 'City:', user['address']['city'])
            print('---')
    
except requests.exceptions.RequestException as e:
    print("Error fetching data from API:", e)