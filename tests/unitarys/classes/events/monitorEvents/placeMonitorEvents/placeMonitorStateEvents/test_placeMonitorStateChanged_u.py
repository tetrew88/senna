"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorStateChanged
    target = PlaceMonitorTarget()
    mothers = (MonitorStateChanged, PlaceMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "placeMonitorStateEvent",
        "event": "place monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a place monitor state changed event"
    }