"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorExpired import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorExpired_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorExpired

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorExpired
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorExpired, ProgrammedTaskMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleEvent",
        "event": "programmed task monitor expired",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor expired event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor expired event"
    }
