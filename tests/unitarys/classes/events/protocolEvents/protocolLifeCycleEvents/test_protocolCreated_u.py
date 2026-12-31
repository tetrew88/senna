"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolCreated
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleEvent,)
    defaultValues = {
        "eventType": "protocolLifeCycleEvent",
        "event": "protocol created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol created event",
        "classDescription": "class contained all basic information/functinality of a protocol created event"
    }