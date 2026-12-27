"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.operatingSystemEvents.operatingSystemMetadataEvents.operatingSystemMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_operatingSystemMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the OperatingSystemMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = OperatingSystemMetadataEvent
    target = OperatingSystemTarget()
    mothers = (SystemComponentMetadataEvent, OperatingSystemEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "operatingSystemMetadataEvent",
        "event": "operating system metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of operating system metadata event",
        "classDescription": "class contained all basic information/functinality of an operating system metadata event"
    }
