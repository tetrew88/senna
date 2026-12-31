"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolExpired
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleEvent,)
    defaultValues = {
        "eventType": "protocolLifeCycleEvent",
        "event": "protocol expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol expired event",
        "classDescription": "class contained all basic information/functinality of a protocol expired event"
    }