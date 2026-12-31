"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolInitialized
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleEvent,)
    defaultValues = {
        "eventType": "protocolLifeCycleEvent",
        "event": "protocol initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol initialized event",
        "classDescription": "class contained all basic information/functinality of a protocol initialized event"
    }