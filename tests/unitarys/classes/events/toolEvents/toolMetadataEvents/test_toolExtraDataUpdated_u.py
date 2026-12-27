"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolMetadataEvents.toolExtraDataUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolExtraDataUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolExtraDataUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolExtraDataUpdated
    target = ToolTarget()
    mothers = (ToolMetadataEvent,)
    defaultValues = {
        "modifiedKeys": [],
        "metadataField": "extraData",
        "eventType": "toolMetadataEvent",
        "event": "tool extra data updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool extra data updated event",
        "classDescription": "class contained all basic information/functinality of a tool extra data updated event"
    }
