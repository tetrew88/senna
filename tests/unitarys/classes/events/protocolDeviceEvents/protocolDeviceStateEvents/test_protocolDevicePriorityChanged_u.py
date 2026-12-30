"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDevicePriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDevicePriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDevicePriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDevicePriorityChanged
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "protocolDeviceStateEvent",
        "event": "protocol device priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device priority changed event",
        "classDescription": "class contained all basic information/functinality of a protocol device priority changed event"
    }