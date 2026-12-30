"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceStateEvents.protocolDeviceStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceStateEvent
    target = ProtocolDeviceTarget()
    mothers = (ClassStateEvent, ProtocolDeviceEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolDeviceStateEvent",
        "event": "protocol device state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device state event",
        "classDescription": "class contained all basic information/functinality of a protocol device state event"
    }