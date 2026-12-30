"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedUpdateProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedUpdateMonitor, ProgrammedTaskMonitorLifeCycleError)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleError",
        "event": "failed update programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update programmed task monitor error"
    }
