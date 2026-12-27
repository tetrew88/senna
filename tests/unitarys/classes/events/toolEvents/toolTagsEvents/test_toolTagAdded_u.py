"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolTagAdded
    target = ToolTarget()
    mothers = (ToolTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "toolTagsEvent",
        "event": "tool tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool tag added event",
        "classDescription": "class contained all basic information/functinality of a tool tag added event"
    }
