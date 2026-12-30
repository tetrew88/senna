"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorPriorityChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorPriorityChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorPriorityChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorPriorityChanged
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorPriorityChanged, ProgrammedTaskMonitorStateChanged)
    defaultValues = {
        "stateName": "priority",
        "oldState": "0",
        "newState": "1",
        "eventType": "programmedTaskMonitorStateEvent",
        "event": "programmed task monitor priority changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor priority changed event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor priority changed event"
    }
