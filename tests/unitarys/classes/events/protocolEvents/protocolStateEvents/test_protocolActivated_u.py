"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolActivated
    target = ProtocolTarget()
    mothers = (ProtocolStateChanged,)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "protocolStateEvent",
        "event": "protocol activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol activated event",
        "classDescription": "class contained all basic information/functinality of a protocol activated event"
    }