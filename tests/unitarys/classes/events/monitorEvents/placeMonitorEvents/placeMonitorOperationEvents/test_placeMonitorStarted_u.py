"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorStarted
    target = PlaceMonitorTarget()
    mothers = (MonitorStarted, PlaceMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "placeMonitorOperationEvent",
        "event": "place monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor started event",
        "classDescription": "class contained all basic information/functinality of a place monitor started event"
    }