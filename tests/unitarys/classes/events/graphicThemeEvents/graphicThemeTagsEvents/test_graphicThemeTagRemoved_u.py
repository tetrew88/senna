"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeTagsEvents.graphicThemeTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeTagRemoved
    target = GraphicThemeTarget()
    mothers = (GraphicThemeTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "graphicThemeTagsEvent",
        "event": "graphic theme tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme tag removed event",
        "classDescription": "class contained all basic information/functinality of a graphic theme tag removed event"
    }
