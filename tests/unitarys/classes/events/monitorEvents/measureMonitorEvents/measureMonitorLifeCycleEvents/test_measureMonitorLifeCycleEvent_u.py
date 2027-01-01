"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorLifeCycleEvent
    target = MeasureMonitorTarget()
    mothers = (MonitorLifeCycleEvent, MeasureMonitorEvent)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleEvent",
        "event": "measure monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a measure monitor life cycle event"
    }