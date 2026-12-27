"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolTagsEvent
    target = ToolTarget()
    mothers = (ClassTagsEvent, ToolEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "toolTagsEvent",
        "event": "tool tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool tags event",
        "classDescription": "class contained all basic information/functinality of a tool tags event"
    }
