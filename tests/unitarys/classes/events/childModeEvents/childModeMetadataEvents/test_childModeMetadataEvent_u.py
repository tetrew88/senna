"""extra import"""
import unittest

"""core imports"""
from classes.events.childModeEvents.childModeMetadataEvents.childModeMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_childModeMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ChildModeMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ChildModeMetadataEvent
    target = ChildModeTarget()
    mothers = (ClassMetadataEvent, ChildModeEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "childModeMetadataEvent",
        "event": "child mode metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of child mode metadata event",
        "classDescription": "class contained all basic information/functinality of a child mode metadata event"
    }
