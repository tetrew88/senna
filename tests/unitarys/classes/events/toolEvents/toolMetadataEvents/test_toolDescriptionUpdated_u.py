"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolDescriptionUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolDescriptionUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolDescriptionUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolDescriptionUpdated
    target = ToolTarget()
    mothers = (ToolMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "description",
        "eventType": "toolMetadataEvent",
        "event": "tool description updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool description updated event",
        "classDescription": "class contained all basic information/functinality of a tool description updated event"
    }
