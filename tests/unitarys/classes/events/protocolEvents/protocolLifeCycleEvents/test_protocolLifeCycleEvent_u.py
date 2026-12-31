"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolLifeCycleEvent
    target = ProtocolTarget()
    mothers = (ClassLifeCycleEvent, ProtocolEvent)
    defaultValues = {
        "eventType": "protocolLifeCycleEvent",
        "event": "protocol life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol life cycle event",
        "classDescription": "class contained all basic information/functinality of a protocol life cycle event"
    }