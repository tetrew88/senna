"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolStateEvents.protocolPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolPriorityChanged
    target = ProtocolTarget()
    mothers = (ProtocolStateChanged,)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "protocolStateEvent",
        "event": "protocol priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol priority changed event",
        "classDescription": "class contained all basic information/functinality of a protocol priority changed event"
    }