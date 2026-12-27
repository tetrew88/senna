"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.processMonitorErrors.processMonitorOperationErrors.failedStartProcessMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartProcessMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartProcessMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartProcessMonitor
    target = ProcessMonitorTarget()
    mothers = (FailedStartMonitor, ProcessMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "processMonitorOperationError",
        "event": "failed start process monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start process monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start process monitor error"
    }
