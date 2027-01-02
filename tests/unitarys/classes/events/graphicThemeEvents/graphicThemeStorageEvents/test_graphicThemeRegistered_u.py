"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeRegistered
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "graphicThemeStorageEvent",
        "event": "graphic theme registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme registered event",
        "classDescription": "class contained all basic information/functinality of a graphic theme registered event"
    }
