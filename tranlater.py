import json
from collections import OrderedDict

# Manage core logic by self class
class Settlement :
    @staticmethod
    def default_key(d):
        result = 0
        for key, _ in d.items():
           	# Check key is integer and key is not less than result
            if(type(key) is int and key >= result) :
                # Get new key
                result = key + 1
        d[result] = OrderedDict()
        return result
    
#---------------------------------
# kalkicode.com 
# These methods have not been changed by our tools.
# microtime
# http_build_query
# hash_hmac
# curl_init
# curl_setopt
# php_uname
# phpversion
# curl_exec
# curl_error
# json_decode
#----------------------------


class MagnusBilling :
    api_key = None;
    api_secret = None;
    public_url = None;
    filter = OrderedDict([]);
    def __init__(self,api_key, api_secret) :
        self.api_key = api_key;
        self.api_secret = api_secret;
    
    def query(self,req = OrderedDict([])) :
        # API settings
        key = self.api_key;
        secret = self.api_secret;
        trading_url = self.public_url;
        module = req['module'];
        action = req['action'];
        # generate a nonce to avoid problems with 32bit systems
        mt = microtime().split(' ');
        req['nonce'] = str(mt[1]) + mt[0][2:2 + 6];
        # generate the POST data string
        post_data = http_build_query(req, '', '&');
        sign = hash_hmac('sha512', post_data, secret);
        # generate the extra headers
        headers = OrderedDict([(0,'Key: ' + str(key)),(1,'Sign: ' + str(sign))]);
        # curl handle (initialize if required)
        static ch = None;
        if ((ch == None)) :
            ch = curl_init();
            curl_setopt(ch, CURLOPT_RETURNTRANSFER, True);
            curl_setopt(ch, CURLOPT_USERAGENT, str(str(str('Mozilla/4.0 (compatible; MagnusBilling PHP bot; ' + str(php_uname('a'))) + '; PHP/') + phpversion()) + ')');
        
        curl_setopt(ch, CURLOPT_URL, str(str(str(str(trading_url) + '/index.php/') + str(module)) + '/') + str(action));
        curl_setopt(ch, CURLOPT_POSTFIELDS, post_data);
        curl_setopt(ch, CURLOPT_HTTPHEADER, headers);
        curl_setopt(ch, CURLOPT_SSL_VERIFYPEER, False);
        # run the query
        res = curl_exec(ch);
        if (res == False) :
            throw  Exception('Curl error: ' + str(curl_error(ch)));
        
        dec = json_decode(res, True);
        if (not dec) :
            print(res);
            exit;
        else : 
            return dec;
        
    
    def create(self,module, data = OrderedDict([]), action = 'save') :
        data['module'] = module;
        data['action'] = action;
        data['id'] = 0;
        return self.query(data);
    
    def update(self,module, id, data) :
        data['module'] = module;
        data['action'] = 'save';
        data['id'] = id;
        return self.query(data);
    
    def destroy(self,module, id) :
        return self.query(OrderedDict([('module',module),('action','destroy'),('id',id)]));
    
    def read(self,module, page = 1, action = 'read') :
        return self.query(OrderedDict([('module',module),('action',action),('page',page),('start', 0 if page == 1 else (page - 1) * 25),('limit',25),('filter',json.dumps(self.filter))]));
    
    def buyDID(self,id_did, id_user) :
        return self.query(OrderedDict([('module','did'),('action','buy'),('id',id_did),('id_user',id_user)]));
    
    def getFields(self,module) :
        return self.query(OrderedDict([('module',module),('getFields',1)]));
    
    def createUser(self,data) :
        data['createUser'] = 1;
        data['id'] = 0;
        return self.query(data);
    
    def getModules(self) :
        return self.query(OrderedDict([('getModules',1)]));
    
    def getMenu(self,username) :
        return self.query(OrderedDict([('username',username),('getMenu',1)]));
    
    def getId(self,module, filed, value) :
        self.setFilter(filed, value, 'eq');
        query = self.query(OrderedDict([('module',module),('action','read'),('page',1),('start',0),('limit',1),('filter',json.dumps(self.filter))]));
        self.filter = OrderedDict([]);
        if (isset(query['rows'][0])) :
            return query['rows'][0]['id'];
        
    
    def clearFilter(self) :
        self.filter = OrderedDict([]);
    
    def setFilter(self,field, value, comparison = 'st', type = 'string') :
        k__1 = Settlement.default_key(self.filter)
        self.filter[k__1] = (object) OrderedDict([('type',type),('field',field),('value',value),('comparison',comparison)]);
        
        
