"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolMetadataEvent
    target = ProtocolTarget()
    mothers = (ClassMetadataEvent, ProtocolEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "protocolMetadataEvent",
        "event": "protocol metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol metadata event",
        "classDescription": "class contained all basic information/functinality of a protocol metadata event"
    }