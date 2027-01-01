"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorOperationEvents.measureMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorStopped
    target = MeasureMonitorTarget()
    mothers = (MonitorStopped, MeasureMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "measureMonitorOperationEvent",
        "event": "measure monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a measure monitor stopped event"
    }