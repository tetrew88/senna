"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorEvent
    target = MeasureMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "measureMonitorEvent",
        "event": "measure monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor event",
        "classDescription": "class contained all basic information/functinality of all measure monitor event of the core"
    }