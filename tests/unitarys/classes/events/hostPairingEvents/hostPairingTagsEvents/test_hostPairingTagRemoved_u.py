"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingTagRemoved
    target = HostPairingTarget()
    mothers = (HostPairingTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "hostPairingTagsEvent",
        "event": "host pairing tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing tag removed event",
        "classDescription": "class contained all basic information/functinality of a host pairing tag removed event"
    }
