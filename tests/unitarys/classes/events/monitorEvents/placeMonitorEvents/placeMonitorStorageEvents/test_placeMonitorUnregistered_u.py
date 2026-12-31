"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStorageEvents.placeMonitorUnregistered import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorUnregistered_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorUnregistered

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorUnregistered
    target = PlaceMonitorTarget()
    mothers = (MonitorUnregistered, PlaceMonitorStorageEvent)
    defaultValues = {
        "storageName": "",
        "storageAction": "unregister",
        "eventType": "placeMonitorStorageEvent",
        "event": "place monitor unregistered",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor unregistered event",
        "classDescription": "class contained all basic information/functinality of a place monitor unregistered event"
    }