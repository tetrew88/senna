"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorOperationEvents.placeMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorOperationEvent
    target = PlaceMonitorTarget()
    mothers = (MonitorOperationEvent, PlaceMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "placeMonitorOperationEvent",
        "event": "place monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor operation event",
        "classDescription": "class contained all basic information/functinality of a place monitor operation event"
    }