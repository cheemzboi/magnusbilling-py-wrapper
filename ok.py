import time
import datetime
import re
import urllib
import urllib.request
import urllib.parse
import hashlib
import os 
import hmac
import requests
import dotenv
dotenv.load_dotenv()
kkey = str(os.getenv("magnuskey"))
ssecret = str(os.getenv("magnussecret"))
mggurl = str(os.getenv("magnusurl"))
secret = str(os.getenv("magnussecret"))
data={'nonce': '1'}
dt = datetime.datetime.now()
mt=time.mktime(dt.timetuple()) + dt.microsecond / 1000000.0 
mggurl = str(os.getenv("magnusurl"))
#headers={'Key: ' + (kkey),'Sign: ' + (sign)}
dt = datetime.datetime.now()
mt=time.mktime(dt.timetuple()) + dt.microsecond / 1000000.0 
#data['nonce'] = str(mt[1]) + mt[0][2:2 + 6]
data['nonce'] = re.sub('\.', '', str(mt))
print(data.get('nonce'))
print(dt)
print(mt)
print(data.get('nonce'))
post_url=urllib.parse.urlencode(data)

result = hashlib.sha512(str.encode(secret))
print(result.hexdigest())
print(hmac.new(key=str(secret).encode(),msg=str(post_url).encode(),  digestmod=hashlib.sha256).hexdigest())


resp=requests.get("http://20.220.208.42/mbilling/index.php/statusSystem/read?_dc=1669880779268&page=1&start=0&limit=25")
print(resp.text)