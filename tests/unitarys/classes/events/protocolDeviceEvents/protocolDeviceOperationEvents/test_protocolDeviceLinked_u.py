"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceLinked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceLinked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceLinked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceLinked
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceOperationEvent,)
    defaultValues = {
        "protocolDeviceAction": "link",
        "protocolDeviceAttributeName": "",
        "protocolDeviceOldValue": "",
        "protocolDeviceNewValue": "",
        "eventType": "protocolDeviceOperationEvent",
        "event": "protocol device linked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device linked event",
        "classDescription": "class contained all basic information/functinality of a protocol device linked event"
    }