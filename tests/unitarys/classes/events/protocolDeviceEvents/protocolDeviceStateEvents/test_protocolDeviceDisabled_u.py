"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceDisabled
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolDeviceStateEvent",
        "event": "protocol device disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device disabled event",
        "classDescription": "class contained all basic information/functinality of a protocol device disabled event"
    }