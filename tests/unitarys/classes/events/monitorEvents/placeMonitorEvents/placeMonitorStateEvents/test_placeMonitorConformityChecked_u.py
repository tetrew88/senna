"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorStateEvents.placeMonitorConformityChecked import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorConformityChecked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorConformityChecked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorConformityChecked
    target = PlaceMonitorTarget()
    mothers = (MonitorConformityChecked, PlaceMonitorStateChanged)
    defaultValues = {
        "stateName": "isConform",
        "oldState": "False",
        "newState": "True",
        "eventType": "placeMonitorStateEvent",
        "event": "place monitor conformity checked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor conformity checked event",
        "classDescription": "class contained all basic information/functinality of a place monitor conformity checked event"
    }