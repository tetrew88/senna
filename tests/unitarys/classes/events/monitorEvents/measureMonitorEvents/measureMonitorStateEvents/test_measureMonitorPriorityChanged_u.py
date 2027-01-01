"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorStateEvents.measureMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorPriorityChanged
    target = MeasureMonitorTarget()
    mothers = (MonitorPriorityChanged, MeasureMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "measureMonitorStateEvent",
        "event": "measure monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a measure monitor priority changed event"
    }