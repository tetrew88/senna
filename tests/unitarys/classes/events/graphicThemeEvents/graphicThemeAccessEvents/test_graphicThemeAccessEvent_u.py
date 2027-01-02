"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeAccessEvents.graphicThemeAccessEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeAccessEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeAccessEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeAccessEvent
    target = GraphicThemeTarget()
    mothers = (ClassAccessEvent, GraphicThemeEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "read",
        "eventType": "graphicThemeAccessEvent",
        "event": "graphic theme access event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme access event",
        "classDescription": "class contained all basic information/functinality of a graphic theme access event"
    }
