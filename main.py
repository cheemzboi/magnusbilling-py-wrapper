import re
import requests
import hashlib
import os 
import dotenv
import time 
import datetime
import collections
import urllib
import hmac
import json
#from collections import OrderedDict
 




dotenv.load_dotenv()
kkey = str(os.getenv("magnuskey"))
ssecret = str(os.getenv("magnussecret"))
mggurl = str(os.getenv("magnusurl"))


class MagnusBilling:
    def __init__(self, url, api_key, secret):
        self.url = url
        self.key = api_key
        self.secret = secret 
        self.filter=[]
    def query(self, data:dict):
        self.data=data
        self.module = data.get('module')
        self.action = data.get('action')
        
        #nonce
        dt = datetime.datetime.now()
        mt=time.mktime(dt.timetuple()) + dt.microsecond / 1000000.0 
        data['nonce'] = re.sub('\.', '', str(mt))
        
        
        #sign
        self.post_url=urllib.parse.urlencode(data)
        sign=hmac.new(key=str(self.secret).encode(),msg=str(self.post_url).encode(),  digestmod=hashlib.sha512).hexdigest()
        
        #extra header
        headers={'Key': (self.key),'Sign': (sign),'Content-Type': 'application/x-www-form-urlencoded','user-agent': 'Mozilla/4.0 (compatible; MagnusBilling PHP bot; Linux checker 4.9.0-14-amd64 #1 SMP Debian 4.9.246-2 (2020-12-17) x86_64; PHP/7.1.1-1)'}
        #headers = {{'Key: ' + str(self.key)},{'Sign: ' + str(sign)}}
        print(headers)
        #request
        if self.module == 'None':
            mix=f'{(self.url)}/index.php/'
        elif self.action == 'None':
            mix=f'{(self.url)}/index.php/{(self.module)}'
        else:
            mix=f'{(self.url)}/index.php/{(self.module)}/{(self.action)}'
        print(mix)
        #mixer=f'{(self.url)}/index.php/getMenu'
        #print(mixer)
        print(self.post_url)
        
        resp=requests.post(url=mix, data=self.post_url, headers=headers)
        print(resp.content)
        print(resp.json())
    
    
    def getMenu(self,username) :
        return self.query(data={'username': username,'getMenu': 1})
    
    def createUser(self,data:dict) :
        data['createUser'] = 1;
        data['id'] = 0;
        return self.query(data);
    def read(self,module, page = 1, action = 'read') :
        return self.query(data={'module':module,'action':action,'page':page,'start': 0 if page == 1 else (page - 1) * 25,'limit':25})

  


m=MagnusBilling(url=mggurl, api_key=kkey, secret=ssecret)

#m.getMenu(username='user1')
m.read('sip', 1)
#m.createUser(data={'username': 'test','password': 'test','firstname': 'test','lastname': 'test','email': 'hi'})

