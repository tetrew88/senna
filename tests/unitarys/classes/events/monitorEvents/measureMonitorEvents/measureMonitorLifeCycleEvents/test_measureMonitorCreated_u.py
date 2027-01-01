"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorCreated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorCreated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorCreated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorCreated
    target = MeasureMonitorTarget()
    mothers = (MonitorCreated, MeasureMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleEvent",
        "event": "measure monitor created",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor created event",
        "classDescription": "class contained all basic information/functinality of a measure monitor created event"
    }