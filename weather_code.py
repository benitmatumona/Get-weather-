import json, requests

def main():
    city = input("Enter city name: ")
    get_weather(city)

def get_weather(city):
    url = f'https://api.openweathermap.org/data/2.5/weather?q={city}&appid=6dcef1827f608898fc6923a6305a724e&units=metric'
    try:
        response = requests.get(url)
        response.raise_for_status()
        print(json.dumps(response.json(), indent=4))
    except requests.exceptions.HTTPError as http_err:
        if http_error.response.status_code == 404:
            print(f'Error: city {city} not found')
        elif http_error.response.status_code == 401:
            print('Error: Invalid API key')
        else:
            print(f'HTTP Error: {http_error}')
    except requests.exceptions.ConnectionError:
        print(f'No connection')
    except requests.exceptions.Timeout:
        print(f'Connection timeout')
    except Exception as err:
        print(f'An error occured {err}')

if __name__ == '__main__':
    main()