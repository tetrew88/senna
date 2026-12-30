"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorStarted import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorStarted_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorStarted

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorStarted
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorStarted, ProgrammedTaskMonitorOperationEvent)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "programmedTaskMonitorOperationEvent",
        "event": "programmed task monitor started",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor started event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor started event"
    }
