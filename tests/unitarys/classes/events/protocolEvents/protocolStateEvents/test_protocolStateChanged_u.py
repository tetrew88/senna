"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolStateChanged
    target = ProtocolTarget()
    mothers = (ProtocolStateEvent,)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "protocolStateEvent",
        "event": "protocol state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol state changed event",
        "classDescription": "class contained all basic information/functinality of a protocol state changed event"
    }