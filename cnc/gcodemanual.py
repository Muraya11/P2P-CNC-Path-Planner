from plc_utils import read_data,write_data
import json,time

from snap7.client import Client as SnapClient
import sys
global skip
import json
skip = False

def act(plc,cmd):
    global skip
    if cmd == "G1":
        write_data(plc,'DB1.DBW20',1)
        print("Linear Interpolate")
    
    elif cmd == "G0":
        write_data(plc,'DB1.DBW20',0)
        print("Rapid Positioning")
        
    
    
    elif cmd[0] == "X":
        try:
            write_data(plc,"MD50",cmd[1:])
            print("Move in the X direction by: {} units".format( cmd[1:] ))
        except:
            pass
    
    elif cmd[0] == "Y":
        try:
            write_data(plc,"MD54",cmd[1:])
            print("Move in the Y direction by: {} units".format( cmd[1:] ))
        except:
            pass

    elif cmd[0] == "A":
        try:
            write_data(plc,"MD74",cmd[1:])
            print("Move in the A direction by: {} degrees".format( cmd[1:] ))
        except:
            pass 
    elif cmd[0] == "B":
        try:
            write_data(plc,"MD78",cmd[1:])
            print("Move in the B direction by: {} degrees".format( cmd[1:] ))
        except:
            pass       
    
    elif cmd[0] == "Z":
        try:
            write_data(plc,"MD58",cmd[1:])
            print("Move in the Z direction by: {} units,".format( cmd[1:] ))
        except:
            pass
    else:
        skip = True

def intepret(plc,line):
    cmds = line.split()
    for cmd in cmds:
        print(cmd)
        act(plc,cmd)
        time.sleep(.01)

def feed(opc_client,stlfile):
    with open("plc.json", "r") as read_file:
        setupfile = json.load(read_file)
    plc_ip = setupfile['plc_ip']
    
    plc = SnapClient()
    global skip

    skip = False
    try:
        plc.connect(plc_ip, 0, 1)
        plc.get_connected()
    except Exception as msg:
        print(msg)
        sys.exit()
    else:
        stl = open(stlfile,"r")
        stlf = stl.read()
        lines =  stlf.split('\n')
        for line in lines:
            if line[0] != ';':
                intepret(plc,line)    
            
                while read_data(plc,'DB1.DBX6.0') == False and not skip:
                    time.sleep(.1) 



    