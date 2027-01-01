"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorOperationEvents.measureMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorOperationEvent
    target = MeasureMonitorTarget()
    mothers = (MonitorOperationEvent, MeasureMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "measureMonitorOperationEvent",
        "event": "measure monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor operation event",
        "classDescription": "class contained all basic information/functinality of a measure monitor operation event"
    }