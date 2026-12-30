"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorInitialized import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorInitialized_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorInitialized

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorInitialized
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorInitialized, ProgrammedTaskMonitorLifeCycleEvent)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleEvent",
        "event": "programmed task monitor initialized",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor initialized event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor initialized event"
    }
