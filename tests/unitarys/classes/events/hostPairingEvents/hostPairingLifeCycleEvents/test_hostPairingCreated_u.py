"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingCreated
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleEvent,)
    defaultValues = {
        "eventType": "hostPairingLifeCycleEvent",
        "event": "host pairing created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing created event",
        "classDescription": "class contained all basic information/functinality of a host pairing created event"
    }
