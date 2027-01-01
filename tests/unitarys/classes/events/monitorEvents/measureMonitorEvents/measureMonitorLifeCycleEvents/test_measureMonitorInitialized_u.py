"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorInitialized
    target = MeasureMonitorTarget()
    mothers = (MonitorInitialized, MeasureMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleEvent",
        "event": "measure monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a measure monitor initialized event"
    }