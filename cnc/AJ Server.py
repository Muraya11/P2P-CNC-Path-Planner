from opcua import Server
import datetime
import time

server = Server()

url = "opc.tcp://localhost:4840/5cnc"
server.set_endpoint(url)

name = "OPCUA_SERVER_cnc"
addspace = server.register_namespace(name)

# Declare PLC object

node = server.get_objects_node()

plc = node.add_object(addspace, "PLC_S71200")

'''
Definition of OPC Server Variables

'''
xdisp = plc.add_variable(addspace, "X_DISPLACEMENT", 0.0)
ydisp = plc.add_variable(addspace, "Y_DISPLACEMENT", 0.0)
zdisp = plc.add_variable(addspace, "Z_DISPLACEMENT", 0.0)
xpos = plc.add_variable(addspace, "X_POSITION", 0.0)
ypos = plc.add_variable(addspace, "Y_POSITION", 0.0)
zpos = plc.add_variable(addspace, "Z_POSITION", 0.0)
spd = plc.add_variable(addspace, "SPEED", 0.0)
start = plc.add_variable(addspace, "START", False)
running = plc.add_variable(addspace, "RUNNING", False)

xdisp.set_writable()
ydisp.set_writable()
zdisp.set_writable()
xpos.set_writable()
ypos.set_writable()
zpos.set_writable()
spd.set_writable()
start.set_writable()
running.set_writable()

server.start()
print("Server started at {}".format(url))
