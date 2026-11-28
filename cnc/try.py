import client

from types import *
from util import *



class DBObject(object):
    pass


def DBread(plc, db_num, length,daitems):
    data = plc.read_area(areas['DB'],db_num,0,length)

    obj = DObjects

    for item in items:
        value = None
       
        pass

if __name__ == "__main__":

    plc = client.Client()

    plc.connect('192.168.0.1', 0,1)    


