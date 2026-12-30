"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorLifeCycleEvents.programmedTaskMonitorLifeCycleEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorLifeCycleEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorLifeCycleEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorLifeCycleEvent
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorLifeCycleEvent, ProgrammedTaskMonitorEvent)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleEvent",
        "event": "programmed task monitor life cycle event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor life cycle event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor life cycle event"
    }
