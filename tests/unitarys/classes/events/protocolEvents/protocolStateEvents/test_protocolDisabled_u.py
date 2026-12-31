"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDisabled
    target = ProtocolTarget()
    mothers = (ProtocolStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "protocolStateEvent",
        "event": "protocol disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol disabled event",
        "classDescription": "class contained all basic information/functinality of a protocol disabled event"
    }