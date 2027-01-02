"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeSerializationEvents.graphicThemeSerialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeSerialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeSerialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeSerialized
    target = GraphicThemeTarget()
    mothers = (GraphicThemeSerializationEvent,)
    defaultValues = {
        "serializationFormat": "json",
        "eventType": "graphicThemeSerializationEvent",
        "event": "graphic theme serialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme serialized event",
        "classDescription": "class contained all basic information/functinality of a graphic theme serialized event"
    }
