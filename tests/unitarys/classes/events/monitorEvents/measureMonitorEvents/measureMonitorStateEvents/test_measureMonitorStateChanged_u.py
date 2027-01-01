"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorStateChanged
    target = MeasureMonitorTarget()
    mothers = (MonitorStateChanged, MeasureMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "measureMonitorStateEvent",
        "event": "measure monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a measure monitor state changed event"
    }