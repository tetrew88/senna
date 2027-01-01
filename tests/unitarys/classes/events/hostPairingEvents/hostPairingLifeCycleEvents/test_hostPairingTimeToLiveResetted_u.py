"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingTimeToLiveResetted import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingTimeToLiveResetted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingTimeToLiveResetted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingTimeToLiveResetted
    target = HostPairingTarget()
    copiedAttributes = {"oldTimeToLive": "timeToLive", "newTimeToLive": "timeToLive"}
    mothers = (HostPairingTimeToLiveUpdated,)
    defaultValues = {
        "oldTimeToLive": 0,
        "newTimeToLive": 0,
        "eventType": "hostPairingLifeCycleEvent",
        "event": "host pairing time to live resetted",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing time to live resetted event",
        "classDescription": "class contained all basic information/functinality of a host pairing time to live resetted event"
    }
