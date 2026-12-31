"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolLocked
    target = ProtocolTarget()
    mothers = (ProtocolStateChanged,)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolStateEvent",
        "event": "protocol locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol locked event",
        "classDescription": "class contained all basic information/functinality of a protocol locked event"
    }