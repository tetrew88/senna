"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorPriorityChanged
    target = PlaceMonitorTarget()
    mothers = (MonitorPriorityChanged, PlaceMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "placeMonitorStateEvent",
        "event": "place monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a place monitor priority changed event"
    }