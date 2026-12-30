"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceOperationEvents.protocolDeviceInformationChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceInformationChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceInformationChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceInformationChanged
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceOperationEvent,)
    defaultValues = {
        "protocolDeviceAction": "changeInformation",
        "protocolDeviceAttributeName": "",
        "protocolDeviceOldValue": "",
        "protocolDeviceNewValue": "",
        "eventType": "protocolDeviceOperationEvent",
        "event": "protocol device information changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device information changed event",
        "classDescription": "class contained all basic information/functinality of a protocol device information changed event"
    }