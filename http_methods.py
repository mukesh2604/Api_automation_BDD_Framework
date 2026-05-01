import requests


####### // get request

# response=requests.get('https://jsonplaceholder.typicode.com/posts/1')
# data=response.json()
# print(response.status_code)
# print(response.text)
#
# assert data["userId"]==1

def get_request():
        response = requests.get('https://jsonplaceholder.typicode.com/posts/1')
        data=response.json()
        print(response.status_code)
        print(response.text)

        assert data["userId"]==1


def   post_request():
        payload={"title": "foo", "body": "bar", "userId": 1}
        response=requests.post('https://jsonplaceholder.typicode.com/posts', json=payload)
        data=response.json()
        print(response.status_code)
        print(data)




def delete_request():
        delete_response=requests.delete('https://jsonplaceholder.typicode.com/posts/1')
        print(delete_response.status_code)
        data=delete_response.json()
        print(data)


get_request()
post_request()
delete_request()