"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceOperationEvent
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceEvent,)
    defaultValues = {
        "protocolDeviceAction": "",
        "protocolDeviceAttributeName": "",
        "protocolDeviceOldValue": "",
        "protocolDeviceNewValue": "",
        "eventType": "protocolDeviceOperationEvent",
        "event": "protocol device operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device operation event",
        "classDescription": "class contained all basic information/functinality of all protocol device operation event of the core"
    }