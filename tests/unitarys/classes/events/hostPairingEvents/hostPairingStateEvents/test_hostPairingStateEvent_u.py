"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingStateEvents.hostPairingStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingStateEvent
    target = HostPairingTarget()
    mothers = (ClassStateEvent, HostPairingEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "hostPairingStateEvent",
        "event": "host pairing state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing state event",
        "classDescription": "class contained all basic information/functinality of a host pairing state event"
    }
