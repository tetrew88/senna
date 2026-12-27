"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedInitializeProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedInitializeProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedInitializeProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedInitializeProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedInitializeMonitor, ProcessMonitorLifeCycleError)
    defaultValues = {
        "eventType": "processMonitorLifeCycleError",
        "event": "failed initialize process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed initialize process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed initialize process monitor error"
    }
