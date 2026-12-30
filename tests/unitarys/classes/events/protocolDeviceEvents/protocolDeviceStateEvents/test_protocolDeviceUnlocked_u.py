"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceUnlocked
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolDeviceStateEvent",
        "event": "protocol device unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device unlocked event",
        "classDescription": "class contained all basic information/functinality of a protocol device unlocked event"
    }