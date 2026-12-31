"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolEvent
    target = ProtocolTarget()
    mothers = (ClassEvent,)
    defaultValues = {
        "eventType": "protocolEvent",
        "event": "protocol event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol event",
        "classDescription": "class contained all basic information/functinality of all protocol event of the core"
    }