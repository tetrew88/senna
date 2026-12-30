"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceLocked
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolDeviceStateEvent",
        "event": "protocol device locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device locked event",
        "classDescription": "class contained all basic information/functinality of a protocol device locked event"
    }