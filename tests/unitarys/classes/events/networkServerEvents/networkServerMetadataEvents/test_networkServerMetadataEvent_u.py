"""extra import"""
import unittest

"""core imports"""
from classes.events.networkServerEvents.networkServerMetadataEvents.networkServerMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkServerMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkServerMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkServerMetadataEvent
    target = NetworkServerTarget()
    mothers = (ClassMetadataEvent, NetworkServerEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "networkServerMetadataEvent",
        "event": "network server metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network server metadata event",
        "classDescription": "class contained all basic information/functinality of a network server metadata event"
    }
