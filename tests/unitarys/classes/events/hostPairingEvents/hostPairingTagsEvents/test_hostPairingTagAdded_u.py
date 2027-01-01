"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingTagAdded
    target = HostPairingTarget()
    mothers = (HostPairingTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "hostPairingTagsEvent",
        "event": "host pairing tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing tag added event",
        "classDescription": "class contained all basic information/functinality of a host pairing tag added event"
    }
