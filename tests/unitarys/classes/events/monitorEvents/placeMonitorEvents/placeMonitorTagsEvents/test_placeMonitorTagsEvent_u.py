"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagsEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorTagsEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorTagsEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorTagsEvent
    target = PlaceMonitorTarget()
    mothers = (MonitorTagsEvent, PlaceMonitorEvent)
    defaultValues = {
        "tagAction": "",
        "targetTag": "",
        "eventType": "placeMonitorTagsEvent",
        "event": "place monitor tags event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor tags event",
        "classDescription": "class contained all basic information/functinality of a place monitor tags event"
    }