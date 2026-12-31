"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolStateEvent
    target = ProtocolTarget()
    mothers = (ClassStateEvent, ProtocolEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolStateEvent",
        "event": "protocol state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol state event",
        "classDescription": "class contained all basic information/functinality of a protocol state event"
    }