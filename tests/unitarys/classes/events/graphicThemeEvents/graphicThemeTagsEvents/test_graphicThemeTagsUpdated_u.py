"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeTagsEvents.graphicThemeTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeTagsUpdated
    target = GraphicThemeTarget()
    mothers = (GraphicThemeTagsEvent,)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "graphicThemeTagsEvent",
        "event": "graphic theme tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme tags updated event",
        "classDescription": "class contained all basic information/functinality of a graphic theme tags updated event"
    }
