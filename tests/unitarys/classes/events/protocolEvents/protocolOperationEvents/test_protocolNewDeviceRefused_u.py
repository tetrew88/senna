"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolNewDeviceRefused import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolNewDeviceRefused_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolNewDeviceRefused

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolNewDeviceRefused
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent,)
    defaultValues = {
        "protocolAction": "refuseNewDevice",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol new device refused",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol new device refused event",
        "classDescription": "class contained all basic information/functinality of a protocol new device refused event"
    }