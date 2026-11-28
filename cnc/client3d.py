from snap7.client import Client as SnapClient
from opcua import Client
from threading import Thread
import sys
import gcodemanual
import time,json

opc_url = "opc.tcp://localhost:4840/3d/Printer/"
opc_client = Client( opc_url )



if __name__ == "__main__":
    try:
        opc_client.connect()
    except Exception as identifier:
        print("OPCUA Error:")
        print(identifier)
    else:
        opc_client.load_type_definitions()
        print('OPCUA Connected')
        time.sleep(1)


        js = open ('plc.json', 'r')

        jsdata = js.read()

        obj = json.loads(jsdata)

        print(str(obj['plc_ip']))
        

        #with open("plc.json", "r") as read_file:


         #   setupfile = json.load(read_file)
        
        feeding = Thread(target=gcodemanual.feed, args=(opc_client,obj['File']))
        feeding.start()

       # nxing = Thread( target=nx.exec, args=(opc_client,) )
        #nxing.start(