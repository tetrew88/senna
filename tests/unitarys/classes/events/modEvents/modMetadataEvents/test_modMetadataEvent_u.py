"""extra import"""
import unittest

"""core imports"""
from classes.events.modEvents.modMetadataEvents.modMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_modMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ModMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ModMetadataEvent
    target = ModTarget()
    mothers = (ClassMetadataEvent, ModEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "modMetadataEvent",
        "event": "mod metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of mod metadata event",
        "classDescription": "class contained all basic information/functinality of a mod metadata event"
    }
