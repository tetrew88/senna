"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_placeMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = PlaceMonitorUpdated
    target = PlaceMonitorTarget()
    mothers = (MonitorUpdated, PlaceMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "placeMonitorLifeCycleEvent",
        "event": "place monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor updated event",
        "classDescription": "class contained all basic information/functinality of a place monitor updated event"
    }