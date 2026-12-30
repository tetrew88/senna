"""extra import"""
import unittest

"""core imports"""
from classes.events.monitorEvents.programmedTaskMonitorEvents.programmedTaskMonitorStateEvents.programmedTaskMonitorUnlocked import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorUnlocked_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorUnlocked

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorUnlocked
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorUnlocked, ProgrammedTaskMonitorStateChanged)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskMonitorStateEvent",
        "event": "programmed task monitor unlocked",
        "eventCode": 0,
        "eventLevel": 0,
        "description": "instance of programmed task monitor unlocked event",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor unlocked event"
    }
