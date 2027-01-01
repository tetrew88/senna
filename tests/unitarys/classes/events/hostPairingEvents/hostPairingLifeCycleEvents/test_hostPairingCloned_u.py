"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingLifeCycleEvents.hostPairingCloned import *
from tests.commons.commonOperationTests_u import *

class Test_hostPairingCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the HostPairingCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = HostPairingCloned
    target = HostPairingTarget()
    mothers = (HostPairingLifeCycleEvent,)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "hostPairingLifeCycleEvent",
        "event": "host pairing cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing cloned event",
        "classDescription": "class contained all basic information/functinality of a host pairing cloned event"
    }
