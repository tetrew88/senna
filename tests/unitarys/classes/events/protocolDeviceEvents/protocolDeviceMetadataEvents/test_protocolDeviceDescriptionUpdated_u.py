"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceDescriptionUpdated
    target = ProtocolDeviceTarget()
    mothers = (ProtocolDeviceMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "protocolDeviceMetadataEvent",
        "event": "protocol device description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device description updated event",
        "classDescription": "class contained all basic information/functinality of a protocol device description updated event"
    }