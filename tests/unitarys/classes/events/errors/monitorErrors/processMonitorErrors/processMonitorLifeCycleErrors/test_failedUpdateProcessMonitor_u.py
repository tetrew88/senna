"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorLifeCycleErrors.failedUpdateProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedUpdateProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedUpdateProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedUpdateProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedUpdateMonitor, ProcessMonitorLifeCycleError)
    defaultValues = {
        "eventType": "processMonitorLifeCycleError",
        "event": "failed update process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed update process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed update process monitor error"
    }
