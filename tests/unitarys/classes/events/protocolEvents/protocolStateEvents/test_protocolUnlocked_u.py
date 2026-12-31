"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolUnlocked
    target = ProtocolTarget()
    mothers = (ProtocolStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolStateEvent",
        "event": "protocol unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol unlocked event",
        "classDescription": "class contained all basic information/functinality of a protocol unlocked event"
    }