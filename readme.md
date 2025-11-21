# Koha Api calls

For now, this is an easy demo, just to get the api working with oauth2 and to return one biblio

## In koha

enable oauth2
create a key + secret for a user

## run the script

rename creds_sample to creds.py and store your key, secret and api_url
in basic_get, replace the biblio_id with your favorite biblio_id

run the script

you can potentially change the accept headers to these: (the script now expects json or marc-in-json)

0	"application/json"
1	"application/marcxml+xml"
2	"application/marc-in-json"
3	"application/marc"
4	"text/plain"
