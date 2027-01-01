"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingTagsEvent
    target = HostPairingTarget()
    mothers = (ClassTagsEvent, HostPairingEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "hostPairingTagsEvent",
        "event": "host pairing tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing tags event",
        "classDescription": "class contained all basic information/functinality of a host pairing tags event"
    }
