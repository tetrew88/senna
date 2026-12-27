"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemMetadataEvents.systemMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemMetadataEvent
    target = SystemTarget()
    mothers = (ClassMetadataEvent, SystemEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "systemMetadataEvent",
        "event": "system metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system metadata event",
        "classDescription": "class contained all basic information/functinality of a system metadata event"
    }
