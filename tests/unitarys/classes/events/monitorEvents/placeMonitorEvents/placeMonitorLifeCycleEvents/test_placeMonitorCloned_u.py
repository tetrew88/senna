"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.placeMonitorEvents.placeMonitorLifeCycleEvents.placeMonitorCloned import *
from tests.commons.commonOperationTests_u import *

class Test_placeMonitorCloned_u(CommonCloneTests_u, unittest.TestCase):
    """
        testing class of the PlaceMonitorCloned

            heritage:
                CommonCloneTests_u
    """

    eventClass = PlaceMonitorCloned
    target = PlaceMonitorTarget()
    mothers = (MonitorCloned, PlaceMonitorLifeCycleEvent)
    defaultValues = {
        "cloneId": 0,
        "cloneUuid": "",
        "eventType": "placeMonitorLifeCycleEvent",
        "event": "place monitor cloned",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of place monitor cloned event",
        "classDescription": "class contained all basic information/functinality of a place monitor cloned event"
    }