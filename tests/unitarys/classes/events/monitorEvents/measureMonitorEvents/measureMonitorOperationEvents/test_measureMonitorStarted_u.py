"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorOperationEvents.measureMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorStarted
    target = MeasureMonitorTarget()
    mothers = (MonitorStarted, MeasureMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "measureMonitorOperationEvent",
        "event": "measure monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor started event",
        "classDescription": "class contained all basic information/functinality of a measure monitor started event"
    }