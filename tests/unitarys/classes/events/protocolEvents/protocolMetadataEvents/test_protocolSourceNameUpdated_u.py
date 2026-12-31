"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolSourceNameUpdated
    target = ProtocolTarget()
    mothers = (ProtocolMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "protocolMetadataEvent",
        "event": "protocol source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol source name updated event",
        "classDescription": "class contained all basic information/functinality of a protocol source name updated event"
    }