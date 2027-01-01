"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingSourceNameUpdated
    target = HostPairingTarget()
    mothers = (HostPairingMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "hostPairingMetadataEvent",
        "event": "host pairing source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing source name updated event",
        "classDescription": "class contained all basic information/functinality of a host pairing source name updated event"
    }
