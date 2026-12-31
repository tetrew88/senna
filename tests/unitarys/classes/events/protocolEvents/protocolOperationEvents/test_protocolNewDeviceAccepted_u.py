"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolNewDeviceAccepted import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolNewDeviceAccepted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolNewDeviceAccepted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolNewDeviceAccepted
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent,)
    defaultValues = {
        "protocolAction": "acceptNewDevice",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol new device accepted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol new device accepted event",
        "classDescription": "class contained all basic information/functinality of a protocol new device accepted event"
    }