"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolMetadataEvent
    target = ToolTarget()
    mothers = (ClassMetadataEvent, ToolEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "toolMetadataEvent",
        "event": "tool metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool metadata event",
        "classDescription": "class contained all basic information/functinality of a tool metadata event"
    }
