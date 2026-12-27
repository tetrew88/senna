"""extra import"""
import unittest

"""core imports"""
from classes.events.systemEvents.systemComponentEvents.systemComponentMetadataEvents.systemComponentMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_systemComponentMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the SystemComponentMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = SystemComponentMetadataEvent
    target = SystemComponentTarget()
    mothers = (ClassMetadataEvent, SystemComponentEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "systemComponentMetadataEvent",
        "event": "system component metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of system component metadata event",
        "classDescription": "class contained all basic information/functinality of a system component metadata event"
    }
