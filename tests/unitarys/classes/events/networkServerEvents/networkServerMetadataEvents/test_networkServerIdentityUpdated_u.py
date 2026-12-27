"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerIdentityUpdated
    target = NetworkServerTarget()
    mothers = (NetworkServerMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "networkServerMetadataEvent",
        "event": "network server identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server identity updated event",
        "classDescription": "class contained all basic information/functinality of a network server identity updated event"
    }
