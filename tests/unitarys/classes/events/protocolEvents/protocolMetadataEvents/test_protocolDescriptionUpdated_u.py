"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDescriptionUpdated
    target = ProtocolTarget()
    mothers = (ProtocolMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "protocolMetadataEvent",
        "event": "protocol description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol description updated event",
        "classDescription": "class contained all basic information/functinality of a protocol description updated event"
    }