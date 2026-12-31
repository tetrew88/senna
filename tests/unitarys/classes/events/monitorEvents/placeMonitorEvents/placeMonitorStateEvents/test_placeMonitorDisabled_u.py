"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorDisabled import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorDisabled_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorDisabled

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorDisabled
    target = PlaceMonitorTarget()
    mothers = (MonitorDisabled, PlaceMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "placeMonitorStateEvent",
        "event": "place monitor disabled",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor disabled event",
        "classDescription": "class contained all basic information/functinality of a place monitor disabled event"
    }