"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingTimeToLiveUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingTimeToLiveUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingTimeToLiveUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingTimeToLiveUpdated
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleEvent,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "hostPairingLifeCycleEvent",
        "event": "host pairing time to live updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing time to live updated event",
        "classDescription": "class contained all basic information/functinality of a host pairing time to live updated event"
    }
