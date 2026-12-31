"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagRemoved import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorTagRemoved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorTagRemoved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorTagRemoved
    target = PlaceMonitorTarget()
    mothers = (MonitorTagRemoved, PlaceMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "removed",
        "eventType": "placeMonitorTagsEvent",
        "event": "place monitor tag removed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor tag removed event",
        "classDescription": "class contained all basic information/functinality of a place monitor tag removed event"
    }