import requests

URL = 'https://adventofcode.com/2026/day/'

# outputs input to .txt file and returns as string
def get_input(day):
    cf = open('./session_cookie', 'r')
    cookie = cf.read()
    cf.close()

    try:
        with open(day + '.txt') as f:
            return f.read()
    except FileNotFoundError:
        url = URL + day + '/input'
        r = requests.get(url, cookies={'session': cookie})
        if r.status_code != 200:
            print(f'error: status code {r.status_code}')

        text = r.text.rstrip()
        f = open(day + '.txt', 'w')
        f.write(text)
        f.close()

        return text
