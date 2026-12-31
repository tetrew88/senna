"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorActivated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorActivated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorActivated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorActivated
    target = PlaceMonitorTarget()
    mothers = (MonitorActivated, PlaceMonitorStateChanged)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeMonitorStateEvent",
        "event": "place monitor activated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor activated event",
        "classDescription": "class contained all basic information/functinality of a place monitor activated event"
    }