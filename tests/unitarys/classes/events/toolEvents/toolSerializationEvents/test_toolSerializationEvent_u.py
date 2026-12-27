"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolSerializationEvent
    target = ToolTarget()
    mothers = (ClassSerializationEvent, ToolEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "toolSerializationEvent",
        "event": "tool serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool serialization event",
        "classDescription": "class contained all basic information/functinality of a tool serialization event"
    }
