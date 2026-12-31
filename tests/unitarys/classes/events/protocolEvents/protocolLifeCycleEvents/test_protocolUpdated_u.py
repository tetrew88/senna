"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolUpdated
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleEvent,)
    defaultValues = {
        "eventType": "protocolLifeCycleEvent",
        "event": "protocol updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol updated event",
        "classDescription": "class contained all basic information/functinality of a protocol updated event"
    }