"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceUnlinked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceUnlinked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceUnlinked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceUnlinked
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceOperationEvent,)
    defaultValues = {
        "protocolDeviceAction": "unlink",
        "protocolDeviceAttributeName": "",
        "protocolDeviceOldValue": "",
        "protocolDeviceNewValue": "",
        "eventType": "protocolDeviceOperationEvent",
        "event": "protocol device unlinked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device unlinked event",
        "classDescription": "class contained all basic information/functinality of a protocol device unlinked event"
    }