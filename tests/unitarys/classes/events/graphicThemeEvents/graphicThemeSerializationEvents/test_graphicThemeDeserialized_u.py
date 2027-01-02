"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeSerializationEvents.graphicThemeDeserialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeDeserialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeDeserialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeDeserialized
    target = GraphicThemeTarget()
    mothers = (GraphicThemeSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "graphicThemeSerializationEvent",
        "event": "graphic theme deserialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme deserialized event",
        "classDescription": "class contained all basic information/functinality of a graphic theme deserialized event"
    }
