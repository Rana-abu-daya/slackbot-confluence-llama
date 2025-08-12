import ssl
import urllib.request
import ssl
ssl._create_default_https_context = ssl._create_unverified_context

print(urllib.request.urlopen("https://slack.com").read())
