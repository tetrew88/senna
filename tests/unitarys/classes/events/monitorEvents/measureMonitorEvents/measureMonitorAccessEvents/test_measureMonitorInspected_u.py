"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorAccessEvents.measureMonitorInspected import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorInspected_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorInspected

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorInspected
    target = MeasureMonitorTarget()
    mothers = (MonitorInspected, MeasureMonitorAccessEvent)
    defaultValues = {
        "accessorName": "",
        "accessType": "inspect",
        "eventType": "measureMonitorAccessEvent",
        "event": "measure monitor inspected",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor inspected event",
        "classDescription": "class contained all basic information/functinality of a measure monitor inspected event"
    }