"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolLifeCycleEvents.protocolTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolTimeToLiveUpdated
    target = ProtocolTarget()
    mothers = (ProtocolLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "protocolLifeCycleEvent",
        "event": "protocol time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol time to live updated event",
        "classDescription": "class contained all basic information/functinality of a protocol time to live updated event"
    }