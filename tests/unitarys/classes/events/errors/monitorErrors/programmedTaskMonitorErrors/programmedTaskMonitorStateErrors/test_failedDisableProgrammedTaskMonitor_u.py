"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedDisableProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedDisableProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedDisableProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedDisableProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedDisableMonitor, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "True",
        "newState": "False",
        "eventType": "programmedTaskMonitorStateError",
        "event": "failed disable programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed disable programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed disable programmed task monitor error"
    }
