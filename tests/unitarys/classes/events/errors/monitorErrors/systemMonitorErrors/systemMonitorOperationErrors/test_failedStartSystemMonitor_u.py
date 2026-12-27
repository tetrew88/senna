"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.systemMonitorErrors.systemMonitorOperationErrors.failedStartSystemMonitor import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedStartSystemMonitor_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedStartSystemMonitor

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedStartSystemMonitor
    target = SystemMonitorTarget()
    mothers = (FailedStartMonitor, SystemMonitorOperationError)
    defaultValues = {
        "monitorAction": "start",
        "eventType": "systemMonitorOperationError",
        "event": "failed start system monitor",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed start system monitor error",
        "classDescription": "class contained all basic information/functinality of a failed start system monitor error"
    }
