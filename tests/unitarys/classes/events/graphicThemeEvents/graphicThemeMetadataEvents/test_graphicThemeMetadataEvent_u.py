"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeMetadataEvents.graphicThemeMetadataEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeMetadataEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeMetadataEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeMetadataEvent
    target = GraphicThemeTarget()
    mothers = (ClassMetadataEvent, GraphicThemeEvent)
    defaultValues = {
        "metadataField": "",
        "modifiedKeys": [],
        "eventType": "graphicThemeMetadataEvent",
        "event": "graphic theme metadata event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme metadata event",
        "classDescription": "class contained all basic information/functinality of a graphic theme metadata event"
    }
