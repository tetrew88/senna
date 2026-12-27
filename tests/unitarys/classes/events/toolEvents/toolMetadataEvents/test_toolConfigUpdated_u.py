"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolConfigUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolConfigUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolConfigUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolConfigUpdated
    target = ToolTarget()
    mothers = (ToolMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "toolConfig",
        "eventType": "toolMetadataEvent",
        "event": "tool config updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool config updated event",
        "classDescription": "class contained all basic information/functinality of a tool config updated event"
    }
