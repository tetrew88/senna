"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorSaved import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorSaved_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorSaved

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorSaved
    target = PlaceMonitorTarget()
    mothers = (MonitorSaved, PlaceMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "save",
        "eventType": "placeMonitorStorageEvent",
        "event": "place monitor saved",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor saved event",
        "classDescription": "class contained all basic information/functinality of a place monitor saved event"
    }