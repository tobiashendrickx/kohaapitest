# a simple koha api get request using oauth

import requests
import json
import base64
import os
import sys
import time
import creds

# set the api url
api_url = creds.api_url

# set the client id and secret
client_id = creds.client_id
secret = creds.secret

# set the token url
token_url =  creds.api_url + 'oauth/token'

# set the headers
headers = {
    'Content-Type': 'application/x-www-form-urlencoded',
    'Authorization': 'Basic ' + base64.b64encode(bytes(client_id + ':' + secret, 'utf-8')).decode('utf-8')
}

# set the data
data = {
    'grant_type': 'client_credentials'
}

# make the request
response = requests.post(token_url, headers=headers, data=data)

# get the token
token = response.json()['access_token']

# set the headers
headers = {
    'Authorization': 'Bearer ' + token
    ,
    'Accept': 'application/json'
}


biblio_id = 44560

# make the request
response = requests.get(api_url + 'biblios/' + str(biblio_id), headers=headers)

# print the request url
print(response.url)
print(response.headers)
# print the response
print(response)
print(response.json())

print('---------------------------------')


