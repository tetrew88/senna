"""extra import"""
import unittest

"""core imports"""
from classes.events.networkClientEvents.networkClientMetadataEvents.networkClientMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_networkClientMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the NetworkClientMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = NetworkClientMetadataEvent
    target = NetworkClientTarget()
    mothers = (ClassMetadataEvent, NetworkClientEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "networkClientMetadataEvent",
        "event": "network client metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of network client metadata event",
        "classDescription": "class contained all basic information/functinality of a network client metadata event"
    }
