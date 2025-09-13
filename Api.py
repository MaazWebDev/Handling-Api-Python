# API stands for "Application Programming Interface." In simple terms, it's a set of rules and protocols that allow how different software applications can communicate and interact with each other. APIs define the methods and data formats that applications can use to request and exchange information. To retrieve data from a web server, a client application initiates a request, and the server responds with the requested data.



import requests

def fetch_random_user():
    url = 'https://api.freeapi.app/api/v1/public/randomusers/user/random'
    res = requests.get(url)
    data  = res.json()

    if data["success"] and "data" in data:
        user_data = data["data"]
        username = user_data["login"]["username"]
        country = user_data["location"]["country"]
        return username , country
    else:
        raise Exception('Failed To Fetch User Data')
    

def main():
    try:
        username , country = fetch_random_user()
        print(f"Username : {username} \n Country : {country}")
    except Exception as e:
        print(str(e))

if __name__ == '__main__':
    main()