"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.monitorOperationErrors.failedExecuteMonitorCheck import *
from tests.commons.commonTargetEventTests_u import *

class Test_failedExecuteMonitorCheck_u(CommonTargetEventTests_u, unittest.TestCase):
    """
        testing class of the FailedExecuteMonitorCheck

            heritage:
                CommonTargetEventTests_u
    """

    eventClass = FailedExecuteMonitorCheck
    target = MonitorTarget()
    mothers = (MonitorOperationError,)
    defaultValues = {
        "monitorAction": "check",
        "eventType": "monitorOperationError",
        "event": "failed execute monitor check",
        "eventCode": 500,
        "eventLevel": 2,
        "description": "instance of failed execute monitor check error",
        "classDescription": "class contained all basic information/functinality of a failed execute monitor check error"
    }
