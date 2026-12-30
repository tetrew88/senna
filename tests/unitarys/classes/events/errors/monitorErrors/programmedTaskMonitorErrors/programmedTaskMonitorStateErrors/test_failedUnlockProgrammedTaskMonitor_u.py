"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedUnlockProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUnlockProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUnlockProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUnlockProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedUnlockMonitor, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskMonitorStateError",
        "event": "failed unlock programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed unlock programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed unlock programmed task monitor error"
    }
