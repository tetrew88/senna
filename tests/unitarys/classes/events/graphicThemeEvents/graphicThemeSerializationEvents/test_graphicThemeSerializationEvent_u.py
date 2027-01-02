"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeSerializationEvents.graphicThemeSerializationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeSerializationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeSerializationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeSerializationEvent
    target = GraphicThemeTarget()
    mothers = (ClassSerializationEvent, GraphicThemeEvent)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "graphicThemeSerializationEvent",
        "event": "graphic theme serialization event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme serialization event",
        "classDescription": "class contained all basic information/functinality of a graphic theme serialization event"
    }
