"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingInitialized
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleEvent,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleEvent",
        "event": "host pairing initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing initialized event",
        "classDescription": "class contained all basic information/functinality of a host pairing initialized event"
    }
