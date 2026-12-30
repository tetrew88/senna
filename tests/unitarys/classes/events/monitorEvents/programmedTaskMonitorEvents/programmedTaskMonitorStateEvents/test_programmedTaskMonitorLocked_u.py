"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorLocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorLocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorLocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorLocked
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorLocked, ProgrammedTaskMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskMonitorStateEvent",
        "event": "programmed task monitor locked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor locked event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor locked event"
    }
