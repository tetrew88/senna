"""extra import"""
import unittest

"""core imports"""
from classes.events.hostPairingEvents.hostPairingMetadataEvents.hostPairingExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_hostPairingExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the HostPairingExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = HostPairingExtraDataUpdated
    target = HostPairingTarget()
    mothers = (HostPairingMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "hostPairingMetadataEvent",
        "event": "host pairing extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of host pairing extra data updated event",
        "classDescription": "class contained all basic information/functinality of a host pairing extra data updated event"
    }
