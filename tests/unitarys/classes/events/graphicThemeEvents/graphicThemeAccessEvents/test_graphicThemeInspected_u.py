"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeAccessEvents.graphicThemeInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeInspected
    target = GraphicThemeTarget()
    mothers = (GraphicThemeAccessEvent,)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "graphicThemeAccessEvent",
        "event": "graphic theme inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme inspected event",
        "classDescription": "class contained all basic information/functinality of a graphic theme inspected event"
    }
