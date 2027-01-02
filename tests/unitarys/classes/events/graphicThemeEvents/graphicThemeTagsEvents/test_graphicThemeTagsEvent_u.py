"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeTagsEvents.graphicThemeTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeTagsEvent
    target = GraphicThemeTarget()
    mothers = (ClassTagsEvent, GraphicThemeEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "graphicThemeTagsEvent",
        "event": "graphic theme tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme tags event",
        "classDescription": "class contained all basic information/functinality of a graphic theme tags event"
    }
