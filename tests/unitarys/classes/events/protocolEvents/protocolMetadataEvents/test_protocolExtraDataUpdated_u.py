"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolEvents.protocolMetadataEvents.protocolExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolExtraDataUpdated
    target = ProtocolTarget()
    mothers = (ProtocolMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "protocolMetadataEvent",
        "event": "protocol extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol extra data updated event",
        "classDescription": "class contained all basic information/functinality of a protocol extra data updated event"
    }