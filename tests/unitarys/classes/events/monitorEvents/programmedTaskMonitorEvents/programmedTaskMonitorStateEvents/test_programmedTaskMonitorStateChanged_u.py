"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorStateChanged import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorStateChanged_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorStateChanged

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorStateChanged
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorStateChanged, ProgrammedTaskMonitorStateEvent)
    defaultValues = {
        "stateName": "",
        "oldState": "",
        "newState": "",
        "eventType": "programmedTaskMonitorStateEvent",
        "event": "programmed task monitor state changed",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor state changed event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor state changed event"
    }
