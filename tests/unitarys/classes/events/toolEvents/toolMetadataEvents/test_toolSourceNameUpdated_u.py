"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolSourceNameUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolSourceNameUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolSourceNameUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolSourceNameUpdated
    target = ToolTarget()
    mothers = (ToolMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "sourceName",
        "eventType": "toolMetadataEvent",
        "event": "tool source name updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool source name updated event",
        "classDescription": "class contained all basic information/functinality of a tool source name updated event"
    }
