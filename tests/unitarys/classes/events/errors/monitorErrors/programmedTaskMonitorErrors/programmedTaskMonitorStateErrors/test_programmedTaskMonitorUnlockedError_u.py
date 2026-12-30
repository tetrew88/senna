"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.programmedTaskMonitorUnlockedError import *
from tests.commons.commonTargetEventTests_u import *

class Test_programmedTaskMonitorUnlockedError_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the ProgrammedTaskMonitorUnlockedError

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = ProgrammedTaskMonitorUnlockedError
    target = ProgrammedTaskMonitorTarget()
    mothers = (MonitorUnlockedError, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskMonitorStateError",
        "event": "programmed task monitor unlocked error",
        "eventCode": 409,
        "eventLevel": 2,
        "description": "instance of programmed task monitor unlocked error",
        "classDescription": "class contained all basic information/functinality of a programmed task monitor unlocked error"
    }
