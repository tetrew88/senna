"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorStateErrors.failedActivateProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedActivateProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedActivateProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedActivateProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedActivateMonitor, ProgrammedTaskMonitorStateError)
    defaultValues = {
        "stateName": "isActive",
        "oldState": "False",
        "newState": "True",
        "eventType": "programmedTaskMonitorStateError",
        "event": "failed activate programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed activate programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed activate programmed task monitor error"
    }
