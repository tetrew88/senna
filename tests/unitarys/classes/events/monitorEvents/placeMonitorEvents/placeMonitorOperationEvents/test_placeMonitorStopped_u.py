"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorStopped
    target = PlaceMonitorTarget()
    mothers = (MonitorStopped, PlaceMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "placeMonitorOperationEvent",
        "event": "place monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a place monitor stopped event"
    }