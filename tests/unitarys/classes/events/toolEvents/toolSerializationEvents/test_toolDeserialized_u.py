"""extra import"""
import unittest

"""core imports"""
from classes.events.toolEvents.toolSerializationEvents.toolDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_toolDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ToolDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ToolDeserialized
    target = ToolTarget()
    mothers = (ToolSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "toolSerializationEvent",
        "event": "tool deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of tool deserialized event",
        "classDescription": "class contained all basic information/functinality of a tool deserialized event"
    }
