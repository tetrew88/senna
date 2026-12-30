"""extra import"""
import unittest

"""core imports"""
from classes.events.protocolDeviceEvents.protocolDeviceMetadataEvents.protocolDeviceMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_protocolDeviceMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProtocolDeviceMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProtocolDeviceMetadataEvent
    target = ProtocolDeviceTarget()
    mothers = (ClassMetadataEvent, ProtocolDeviceEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "protocolDeviceMetadataEvent",
        "event": "protocol device metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of protocol device metadata event",
        "classDescription": "class contained all basic information/functinality of a protocol device metadata event"
    }