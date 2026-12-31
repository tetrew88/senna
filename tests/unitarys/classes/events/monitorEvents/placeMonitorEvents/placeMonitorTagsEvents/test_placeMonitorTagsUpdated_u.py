"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorTagsEvents.placeMonitorTagsUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorTagsUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorTagsUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorTagsUpdated
    target = PlaceMonitorTarget()
    mothers = (MonitorTagsUpdated, PlaceMonitorTagsEvent)
    defaultValues = {
        "targetTag": "",
        "tagAction": "updated",
        "eventType": "placeMonitorTagsEvent",
        "event": "place monitor tags updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor tags updated event",
        "classDescription": "class contained all basic information/functinality of a place monitor tags updated event"
    }