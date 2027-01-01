"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingDescriptionUpdated
    target = HostPairingTarget()
    mothers = (HostPairingMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "hostPairingMetadataEvent",
        "event": "host pairing description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing description updated event",
        "classDescription": "class contained all basic information/functinality of a host pairing description updated event"
    }
