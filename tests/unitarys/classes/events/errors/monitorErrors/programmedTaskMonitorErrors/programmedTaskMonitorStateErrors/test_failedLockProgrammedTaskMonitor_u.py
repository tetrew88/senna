"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedLockProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedLockProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedLockProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedLockProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedLockMonitor, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "readOnly",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskMonitorStateError",
        "event": "failed lock programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed lock programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed lock programmed task monitor error"
    }
