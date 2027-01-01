"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingMetadataEvent
    target = HostPairingTarget()
    mothers = (ClassMetadataEvent, HostPairingEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "hostPairingMetadataEvent",
        "event": "host pairing metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing metadata event",
        "classDescription": "class contained all basic information/functinality of a host pairing metadata event"
    }
