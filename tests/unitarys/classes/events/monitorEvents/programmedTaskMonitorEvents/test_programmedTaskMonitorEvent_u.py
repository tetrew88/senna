"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorEvent
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorEvent,)
    defaultValues = {
        "eventType": "programmedTaskMonitorEvent",
        "event": "programmed task monitor event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor event",
        "classDescription": "class contained all basic information/functinality of all programmed task monitor event of the core"
    }
