"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedCloneProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedCloneProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedCloneProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedCloneProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedCloneMonitor, ProcessMonitorLifeCycleError)
    defaultValues = {
        "eventType": "processMonitorLifeCycleError",
        "event": "failed clone process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed clone process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed clone process monitor error"
    }
