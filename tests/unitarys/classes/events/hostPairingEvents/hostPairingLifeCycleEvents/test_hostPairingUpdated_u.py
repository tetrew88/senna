"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingUpdated
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleEvent,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleEvent",
        "event": "host pairing updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing updated event",
        "classDescription": "class contained all basic information/functinality of a host pairing updated event"
    }
