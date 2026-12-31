"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorRegistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorRegistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorRegistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorRegistered
    target = PlaceMonitorTarget()
    mothers = (MonitorRegistered, PlaceMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "register",
        "eventType": "placeMonitorStorageEvent",
        "event": "place monitor registered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor registered event",
        "classDescription": "class contained all basic information/functinality of a place monitor registered event"
    }