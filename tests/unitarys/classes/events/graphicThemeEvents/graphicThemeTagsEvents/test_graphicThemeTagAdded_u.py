"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeTagsEvents.graphicThemeTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeTagAdded
    target = GraphicThemeTarget()
    mothers = (GraphicThemeTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "graphicThemeTagsEvent",
        "event": "graphic theme tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme tag added event",
        "classDescription": "class contained all basic information/functinality of a graphic theme tag added event"
    }
