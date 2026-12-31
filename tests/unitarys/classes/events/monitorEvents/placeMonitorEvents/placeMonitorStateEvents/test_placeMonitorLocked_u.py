"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorLocked
    target = PlaceMonitorTarget()
    mothers = (MonitorLocked, PlaceMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeMonitorStateEvent",
        "event": "place monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor locked event",
        "classDescription": "class contained all basic information/functinality of a place monitor locked event"
    }