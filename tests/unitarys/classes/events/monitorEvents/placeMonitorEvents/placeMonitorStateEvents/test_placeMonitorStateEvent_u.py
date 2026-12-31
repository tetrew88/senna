"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorStateEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorStateEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorStateEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorStateEvent
    target = PlaceMonitorTarget()
    mothers = (MonitorStateEvent, PlaceMonitorEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "placeMonitorStateEvent",
        "event": "place monitor state event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor state event",
        "classDescription": "class contained all basic information/functinality of a place monitor state event"
    }