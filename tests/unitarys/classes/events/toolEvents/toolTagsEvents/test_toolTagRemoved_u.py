"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolTagRemoved
    target = ToolTarget()
    mothers = (ToolTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "toolTagsEvent",
        "event": "tool tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool tag removed event",
        "classDescription": "class contained all basic information/functinality of a tool tag removed event"
    }
