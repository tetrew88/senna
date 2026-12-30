"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorOperationEvents.programmedTaskMonitorOperationEvent import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorOperationEvent_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorOperationEvent

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorOperationEvent
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorOperationEvent, ProgrammedTaskMonitorEvent)
    defaultValues = {
        "monitorAction": "",
        "eventType": "programmedTaskMonitorOperationEvent",
        "event": "programmed task monitor operation event",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor operation event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor operation event"
    }
