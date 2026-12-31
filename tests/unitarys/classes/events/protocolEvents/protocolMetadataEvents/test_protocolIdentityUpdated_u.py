"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolIdentityUpdated
    target = ProtocolTarget()
    mothers = (ProtocolMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "protocolMetadataEvent",
        "event": "protocol identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol identity updated event",
        "classDescription": "class contained all basic information/functinality of a protocol identity updated event"
    }