"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorModificationDenied import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorModificationDenied_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorModificationDenied

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorModificationDenied
    target = PlaceMonitorTarget()
    mothers = (MonitorModificationDenied, PlaceMonitorStateEvent)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "True",
        "eventType": "placeMonitorStateEvent",
        "event": "place monitor modification denied",
        "eventCode": 0,
        "eventLevel": 2,
        "description": "instance of place monitor modification denied event",
        "classDescription": "class contained all basic information/functinality of a place monitor modification denied event"
    }