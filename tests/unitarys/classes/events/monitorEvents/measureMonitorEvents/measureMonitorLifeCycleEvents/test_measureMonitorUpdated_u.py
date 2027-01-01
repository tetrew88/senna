"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.measureMonitorEvents.measureMonitorLifeCycleEvents.measureMonitorUpdated import *
from tests.commons.commonTargetEventTests_u import *

class Test_measureMonitorUpdated_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the MeasureMonitorUpdated

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = MeasureMonitorUpdated
    target = MeasureMonitorTarget()
    mothers = (MonitorUpdated, MeasureMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "measureMonitorLifeCycleEvent",
        "event": "measure monitor updated",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of measure monitor updated event",
        "classDescription": "class contained all basic information/functinality of a measure monitor updated event"
    }