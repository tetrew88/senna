"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorLoaded import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorLoaded_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorLoaded

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorLoaded
    target = PlaceMonitorTarget()
    mothers = (MonitorLoaded, PlaceMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "load",
        "eventType": "placeMonitorStorageEvent",
        "event": "place monitor loaded",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor loaded event",
        "classDescription": "class contained all basic information/functinality of a place monitor loaded event"
    }