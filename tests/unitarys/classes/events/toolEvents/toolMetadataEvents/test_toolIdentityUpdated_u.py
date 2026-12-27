"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolIdentityUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolIdentityUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolIdentityUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolIdentityUpdated
    target = ToolTarget()
    mothers = (ToolMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "identity",
        "eventType": "toolMetadataEvent",
        "event": "tool identity updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool identity updated event",
        "classDescription": "class contained all basic information/functinality of a tool identity updated event"
    }
