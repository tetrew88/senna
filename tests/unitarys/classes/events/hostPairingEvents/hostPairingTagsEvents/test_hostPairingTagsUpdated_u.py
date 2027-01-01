"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingTagsEvents.hostPairingTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingTagsUpdated
    target = HostPairingTarget()
    mothers = (HostPairingTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "hostPairingTagsEvent",
        "event": "host pairing tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing tags updated event",
        "classDescription": "class contained all basic information/functinality of a host pairing tags updated event"
    }
