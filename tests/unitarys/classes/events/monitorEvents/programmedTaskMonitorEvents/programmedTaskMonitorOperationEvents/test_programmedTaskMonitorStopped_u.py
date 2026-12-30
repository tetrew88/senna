"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorStopped import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorStopped_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorStopped

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorStopped
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorStopped, ProgrammedTaskMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "stop",
        "eventType": "programmedTaskMonitorOperationEvent",
        "event": "programmed task monitor stopped",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor stopped event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor stopped event"
    }
