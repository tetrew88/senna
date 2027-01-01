"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingLifeCycleEvent
    target = HostPairingTarget()
    mothers = (ClassLifeCycleEvent, HostPairingEvent)
    defaultValues = {
        "eventType": "hostPairingLifeCycleEvent",
        "event": "host pairing life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing life cycle event",
        "classDescription": "class contained all basic information/functinality of a host pairing life cycle event"
    }
