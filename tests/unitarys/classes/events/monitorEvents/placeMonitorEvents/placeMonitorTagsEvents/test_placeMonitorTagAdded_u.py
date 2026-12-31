"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagAdded import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorTagAdded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorTagAdded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorTagAdded
    target = PlaceMonitorTarget()
    mothers = (MonitorTagAdded, PlaceMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "added",
        "eventType": "placeMonitorTagsEvent",
        "event": "place monitor tag added",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor tag added event",
        "classDescription": "class contained all basic information/functinality of a place monitor tag added event"
    }