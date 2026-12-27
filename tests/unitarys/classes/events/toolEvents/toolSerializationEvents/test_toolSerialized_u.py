"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolSerialized
    target = ToolTarget()
    mothers = (ToolSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "toolSerializationEvent",
        "event": "tool serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool serialized event",
        "classDescription": "class contained all basic information/functinality of a tool serialized event"
    }
