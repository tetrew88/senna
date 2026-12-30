"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedInitializeProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedInitializeMonitor, ProgrammedTaskMonitorLifeCycleError)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleError",
        "event": "failed initialize programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize programmed task monitor error"
    }
