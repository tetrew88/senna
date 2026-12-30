"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.programmedTaskMonitorErrors.programmedTaskMonitorLifeCycleErrors.failedCloneProgrammedTaskMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneProgrammedTaskMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneProgrammedTaskMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneProgrammedTaskMonitor
    target = ProgrammedTaskMonitorTarget()
    mothers = (FailedCloneMonitor, ProgrammedTaskMonitorLifeCycleError)
    defaultValues = {
        "eventType": "programmedTaskMonitorLifeCycleError",
        "event": "failed clone programmed task monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone programmed task monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone programmed task monitor error"
    }
