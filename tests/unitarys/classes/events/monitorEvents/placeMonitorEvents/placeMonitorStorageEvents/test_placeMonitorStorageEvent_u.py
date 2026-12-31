"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorStorageEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorStorageEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorStorageEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorStorageEvent
    target = PlaceMonitorTarget()
    mothers = (MonitorStorageEvent, PlaceMonitorEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "",
        "eventType": "placeMonitorStorageEvent",
        "event": "place monitor storage event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor storage event",
        "classDescription": "class contained all basic information/functinality of a place monitor storage event"
    }