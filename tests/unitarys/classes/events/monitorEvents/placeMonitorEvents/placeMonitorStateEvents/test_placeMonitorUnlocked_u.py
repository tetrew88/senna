"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorUnlocked
    target = PlaceMonitorTarget()
    mothers = (MonitorUnlocked, PlaceMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeMonitorStateEvent",
        "event": "place monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a place monitor unlocked event"
    }