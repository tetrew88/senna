"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolOperationEvents.protocolNewDeviceFound import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolNewDeviceFound_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolNewDeviceFound

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolNewDeviceFound
    target = ProtocolTarget()
    mothers = (ProtocolOperationEvent,)
    defaultValues = {
        "protocolAction": "findNewDevice",
        "protocolAttributeName": "",
        "protocolOldValue": "",
        "protocolNewValue": "",
        "eventType": "protocolOperationEvent",
        "event": "protocol new device found",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol new device found event",
        "classDescription": "class contained all basic information/functinality of a protocol new device found event"
    }