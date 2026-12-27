"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolTagsEvents.toolTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolTagsUpdated
    target = ToolTarget()
    mothers = (ToolTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "toolTagsEvent",
        "event": "tool tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool tags updated event",
        "classDescription": "class contained all basic information/functinality of a tool tags updated event"
    }
