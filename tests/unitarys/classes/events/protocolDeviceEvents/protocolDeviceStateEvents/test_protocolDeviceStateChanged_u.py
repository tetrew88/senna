"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceStateChanged
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolDeviceStateEvent",
        "event": "protocol device state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device state changed event",
        "classDescription": "class contained all basic information/functinality of a protocol device state changed event"
    }