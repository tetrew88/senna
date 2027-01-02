"""extra import"""
import unittest

"""core imports"""
from classes.events.graphicThemeEvents.graphicThemeStorageEvents.graphicThemeUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_graphicThemeUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the GraphicThemeUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = GraphicThemeUnregistered
    target = GraphicThemeTarget()
    mothers = (GraphicThemeStorageEvent,)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "graphicThemeStorageEvent",
        "event": "graphic theme unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of graphic theme unregistered event",
        "classDescription": "class contained all basic information/functinality of a graphic theme unregistered event"
    }
