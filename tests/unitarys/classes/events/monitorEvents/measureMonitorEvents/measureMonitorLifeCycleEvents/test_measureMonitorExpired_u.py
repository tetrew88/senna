"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorExpired
    target = MeasureMonitorTarget()
    mothers = (MonitorExpired, MeasureMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleEvent",
        "event": "measure monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor expired event",
        "classDescription": "class contained all basic information/functinality of a measure monitor expired event"
    }