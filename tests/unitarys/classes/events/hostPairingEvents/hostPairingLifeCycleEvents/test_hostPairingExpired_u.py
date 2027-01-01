"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingExpired
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleEvent,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleEvent",
        "event": "host pairing expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing expired event",
        "classDescription": "class contained all basic information/functinality of a host pairing expired event"
    }
