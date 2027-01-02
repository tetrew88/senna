"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeSaved
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "graphicThemeStorageEvent",
        "event": "graphic theme saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme saved event",
        "classDescription": "class contained all basic information/functinality of a graphic theme saved event"
    }
