"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingIdentityUpdated
    target = HostPairingTarget()
    mothers = (HostPairingMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "hostPairingMetadataEvent",
        "event": "host pairing identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing identity updated event",
        "classDescription": "class contained all basic information/functinality of a host pairing identity updated event"
    }
